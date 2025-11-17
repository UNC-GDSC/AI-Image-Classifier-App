import React, { useState } from 'react';
import './ResultsDisplay.css';

function ResultsDisplay({ results, onReset }) {
  const [showGradCAM, setShowGradCAM] = useState(true);

  const { predictions, original_image, gradcam_image, top_prediction } = results;

  return (
    <div className="results-display">
      <div className="results-header">
        <h2>Classification Results</h2>
        <button onClick={onReset} className="btn-secondary">
          Analyze Another Image
        </button>
      </div>

      <div className="results-content">
        {/* Image Display */}
        <div className="image-section">
          <div className="image-toggle">
            <button
              className={`toggle-btn ${!showGradCAM ? 'active' : ''}`}
              onClick={() => setShowGradCAM(false)}
            >
              Original Image
            </button>
            <button
              className={`toggle-btn ${showGradCAM ? 'active' : ''}`}
              onClick={() => setShowGradCAM(true)}
            >
              Grad-CAM Visualization
            </button>
          </div>

          <div className="image-container">
            <img
              src={showGradCAM ? gradcam_image : original_image}
              alt={showGradCAM ? 'Grad-CAM' : 'Original'}
              className="result-image"
            />
          </div>

          {showGradCAM && (
            <div className="gradcam-info">
              <p>
                <strong>Grad-CAM</strong> highlights the regions that were most important
                for the model's classification decision. Warmer colors (red/yellow) indicate
                higher importance.
              </p>
            </div>
          )}
        </div>

        {/* Predictions */}
        <div className="predictions-section">
          <h3>Top Prediction</h3>
          <div className="top-prediction">
            <div className="prediction-label">{top_prediction.class_name}</div>
            <div className="confidence-bar-container">
              <div
                className="confidence-bar"
                style={{ width: top_prediction.confidence_percent }}
              ></div>
            </div>
            <div className="confidence-text">{top_prediction.confidence_percent}</div>
          </div>

          <h3>All Predictions</h3>
          <div className="all-predictions">
            {predictions.map((pred, index) => (
              <div key={index} className="prediction-item">
                <div className="prediction-rank">#{index + 1}</div>
                <div className="prediction-details">
                  <div className="prediction-name">{pred.class_name}</div>
                  <div className="prediction-bar-container">
                    <div
                      className="prediction-bar"
                      style={{ width: pred.confidence_percent }}
                    ></div>
                  </div>
                </div>
                <div className="prediction-confidence">{pred.confidence_percent}</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default ResultsDisplay;
