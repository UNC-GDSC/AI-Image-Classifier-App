import React, { useState } from 'react';
import axios from 'axios';
import ImageUploader from './components/ImageUploader';
import ResultsDisplay from './components/ResultsDisplay';
import './App.css';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function App() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleImageUpload = async (file) => {
    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const formData = new FormData();
      formData.append('file', file);

      const response = await axios.post(`${API_URL}/predict`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      setResults(response.data);
    } catch (err) {
      console.error('Error uploading image:', err);
      setError(
        err.response?.data?.detail ||
        'Failed to classify image. Please try again.'
      );
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setResults(null);
    setError(null);
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>🤖 ML Image Classifier</h1>
        <p className="subtitle">
          Upload an image to classify objects with AI-powered explainability
        </p>
      </header>

      <main className="App-main">
        {!results && (
          <ImageUploader
            onUpload={handleImageUpload}
            loading={loading}
          />
        )}

        {error && (
          <div className="error-message">
            <p>❌ {error}</p>
            <button onClick={handleReset} className="btn-secondary">
              Try Again
            </button>
          </div>
        )}

        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>Analyzing image...</p>
          </div>
        )}

        {results && !loading && (
          <ResultsDisplay
            results={results}
            onReset={handleReset}
          />
        )}
      </main>

      <footer className="App-footer">
        <p>
          Powered by <strong>FastAPI</strong> + <strong>TensorFlow</strong> + <strong>React</strong>
        </p>
        <p className="tech-stack">
          Features: MobileNetV2 classification | Grad-CAM visualization
        </p>
      </footer>
    </div>
  );
}

export default App;
