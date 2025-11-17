"""
Model handler for TensorFlow/Keras model inference
"""
import numpy as np
import tensorflow as tf
from tensorflow import keras
from PIL import Image
from typing import List, Dict
import logging
import os

logger = logging.getLogger(__name__)


class ModelHandler:
    """Handles model loading and inference"""

    def __init__(self, model_path: str = None):
        """
        Initialize model handler

        Args:
            model_path: Path to saved model (if None, uses MobileNetV2 pretrained)
        """
        self.model_path = model_path
        self.model = None
        self.input_shape = (224, 224)
        self.classes = []

    def load_model(self):
        """Load the ML model"""
        try:
            if self.model_path and os.path.exists(self.model_path):
                # Load custom model
                logger.info(f"Loading custom model from {self.model_path}")
                self.model = keras.models.load_model(self.model_path)
            else:
                # Use pretrained MobileNetV2 for demo
                logger.info("Loading pretrained MobileNetV2 model")
                self.model = keras.applications.MobileNetV2(
                    weights='imagenet',
                    include_top=True,
                    input_shape=(224, 224, 3)
                )

            # Load ImageNet class labels
            self._load_imagenet_classes()

            logger.info(f"Model loaded successfully. Input shape: {self.model.input_shape}")

        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            raise

    def _load_imagenet_classes(self):
        """Load ImageNet class labels"""
        # Download class labels if not present
        try:
            class_idx_path = keras.utils.get_file(
                'imagenet_class_index.json',
                'https://storage.googleapis.com/download.tensorflow.org/data/imagenet_class_index.json'
            )

            import json
            with open(class_idx_path, 'r') as f:
                class_idx = json.load(f)

            # Create list of class names
            self.classes = [class_idx[str(i)][1] for i in range(len(class_idx))]

        except Exception as e:
            logger.warning(f"Could not load ImageNet classes: {str(e)}")
            self.classes = [f"class_{i}" for i in range(1000)]

    def preprocess_image(self, image: Image.Image) -> np.ndarray:
        """
        Preprocess image for model input

        Args:
            image: PIL Image

        Returns:
            Preprocessed numpy array
        """
        # Resize image
        image = image.resize(self.input_shape)

        # Convert to array
        img_array = np.array(image)

        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)

        # Preprocess for MobileNetV2
        img_array = keras.applications.mobilenet_v2.preprocess_input(img_array)

        return img_array

    def predict(self, image: Image.Image, top_k: int = 5) -> List[Dict]:
        """
        Make prediction on image

        Args:
            image: PIL Image
            top_k: Number of top predictions to return

        Returns:
            List of predictions with class name and confidence
        """
        if self.model is None:
            raise RuntimeError("Model not loaded. Call load_model() first.")

        # Preprocess image
        img_array = self.preprocess_image(image)

        # Make prediction
        predictions = self.model.predict(img_array, verbose=0)

        # Get top-k predictions
        top_indices = np.argsort(predictions[0])[::-1][:top_k]

        results = []
        for idx in top_indices:
            results.append({
                'class_idx': int(idx),
                'class_name': self.classes[idx] if idx < len(self.classes) else f"class_{idx}",
                'confidence': float(predictions[0][idx]),
                'confidence_percent': f"{float(predictions[0][idx]) * 100:.2f}%"
            })

        return results

    def get_model_for_gradcam(self):
        """Get the model for Grad-CAM computation"""
        return self.model

    def is_loaded(self) -> bool:
        """Check if model is loaded"""
        return self.model is not None

    def get_model_info(self) -> Dict:
        """Get model information"""
        if self.model is None:
            return {"loaded": False}

        return {
            "loaded": True,
            "input_shape": str(self.model.input_shape),
            "output_shape": str(self.model.output_shape),
            "num_classes": len(self.classes)
        }

    def get_classes(self) -> List[str]:
        """Get list of class names"""
        return self.classes
