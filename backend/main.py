"""
FastAPI backend for ML Image Classification with Grad-CAM visualization
"""
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import numpy as np
from PIL import Image
import io
import base64
from typing import Dict, List
import logging

from model_handler import ModelHandler
from gradcam import GradCAM

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="ML Image Classifier API",
    description="Image classification with Grad-CAM explainability",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize model handler and Grad-CAM
model_handler = ModelHandler()
gradcam = GradCAM(model_handler)


@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    logger.info("Loading ML model...")
    model_handler.load_model()
    logger.info("Model loaded successfully!")


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "ML Image Classifier",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "model_loaded": model_handler.is_loaded(),
        "model_info": model_handler.get_model_info()
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    """
    Classify uploaded image and return predictions with Grad-CAM visualization

    Args:
        file: Uploaded image file

    Returns:
        JSON with predictions and Grad-CAM heatmap
    """
    try:
        # Validate file type
        if not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail="File must be an image"
            )

        # Read and preprocess image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert('RGB')

        logger.info(f"Processing image: {file.filename}, size: {image.size}")

        # Get predictions
        predictions = model_handler.predict(image)

        # Generate Grad-CAM visualization
        gradcam_image = gradcam.generate(image, predictions[0]['class_idx'])

        # Convert Grad-CAM image to base64
        buffered = io.BytesIO()
        gradcam_image.save(buffered, format="PNG")
        gradcam_base64 = base64.b64encode(buffered.getvalue()).decode()

        # Convert original image to base64
        img_buffered = io.BytesIO()
        image.save(img_buffered, format="PNG")
        original_base64 = base64.b64encode(img_buffered.getvalue()).decode()

        return {
            "success": True,
            "predictions": predictions,
            "original_image": f"data:image/png;base64,{original_base64}",
            "gradcam_image": f"data:image/png;base64,{gradcam_base64}",
            "top_prediction": predictions[0]
        }

    except Exception as e:
        logger.error(f"Error processing image: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error processing image: {str(e)}"
        )


@app.get("/classes")
async def get_classes():
    """Get list of available classes"""
    return {
        "classes": model_handler.get_classes(),
        "num_classes": len(model_handler.get_classes())
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
