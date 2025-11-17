"""
Grad-CAM (Gradient-weighted Class Activation Mapping) implementation
for model explainability
"""
import numpy as np
import tensorflow as tf
from tensorflow import keras
from PIL import Image
import cv2
import logging

logger = logging.getLogger(__name__)


class GradCAM:
    """Grad-CAM visualization for CNN models"""

    def __init__(self, model_handler):
        """
        Initialize Grad-CAM

        Args:
            model_handler: ModelHandler instance
        """
        self.model_handler = model_handler

    def _find_target_layer(self, model):
        """
        Find the last convolutional layer in the model

        Args:
            model: Keras model

        Returns:
            Target layer for Grad-CAM
        """
        # Iterate backwards through layers to find last conv layer
        for layer in reversed(model.layers):
            # Check if it's a convolutional layer
            if len(layer.output_shape) == 4:  # Conv layers have 4D output (batch, height, width, channels)
                return layer.name

        raise ValueError("Could not find convolutional layer in model")

    def compute_heatmap(self, image: Image.Image, class_idx: int, layer_name: str = None):
        """
        Compute Grad-CAM heatmap

        Args:
            image: PIL Image
            class_idx: Index of target class
            layer_name: Name of target layer (if None, auto-detect)

        Returns:
            Heatmap as numpy array
        """
        model = self.model_handler.get_model_for_gradcam()

        # Find target layer if not specified
        if layer_name is None:
            layer_name = self._find_target_layer(model)

        logger.info(f"Using layer '{layer_name}' for Grad-CAM")

        # Preprocess image
        img_array = self.model_handler.preprocess_image(image)

        # Create a model that maps the input to the activations of the target layer
        # and the output predictions
        grad_model = keras.Model(
            inputs=model.input,
            outputs=[model.get_layer(layer_name).output, model.output]
        )

        # Compute gradient of the top predicted class with respect to the output feature map
        with tf.GradientTape() as tape:
            conv_outputs, predictions = grad_model(img_array)
            loss = predictions[:, class_idx]

        # Get the gradients of the loss with respect to the output of the target layer
        grads = tape.gradient(loss, conv_outputs)

        # Compute the guided gradients
        # Each entry represents the mean intensity of the gradient for a particular feature map channel
        pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

        # Multiply each channel in the feature map array by its corresponding weight
        conv_outputs = conv_outputs[0]
        heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
        heatmap = tf.squeeze(heatmap)

        # Normalize the heatmap between 0 and 1
        heatmap = tf.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)

        return heatmap.numpy()

    def generate(self, image: Image.Image, class_idx: int, alpha: float = 0.4) -> Image.Image:
        """
        Generate Grad-CAM visualization overlaid on original image

        Args:
            image: PIL Image
            class_idx: Index of target class
            alpha: Transparency of heatmap overlay (0-1)

        Returns:
            PIL Image with Grad-CAM overlay
        """
        try:
            # Compute heatmap
            heatmap = self.compute_heatmap(image, class_idx)

            # Resize image to match model input
            img_resized = image.resize((224, 224))
            img_array = np.array(img_resized)

            # Resize heatmap to match original image size
            heatmap = cv2.resize(heatmap, (img_array.shape[1], img_array.shape[0]))

            # Convert heatmap to RGB
            heatmap = np.uint8(255 * heatmap)

            # Apply colormap (jet colormap for visualization)
            heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

            # Convert BGR to RGB (OpenCV uses BGR)
            heatmap = cv2.cvtColor(heatmap, cv2.COLOR_BGR2RGB)

            # Superimpose the heatmap on original image
            superimposed_img = heatmap * alpha + img_array
            superimposed_img = np.clip(superimposed_img, 0, 255).astype(np.uint8)

            # Convert back to PIL Image
            result = Image.fromarray(superimposed_img)

            return result

        except Exception as e:
            logger.error(f"Error generating Grad-CAM: {str(e)}", exc_info=True)
            # Return original image if Grad-CAM fails
            return image.resize((224, 224))
