import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib
import logging
from typing import Tuple, Union

logger = logging.getLogger(__name__)

class QuantumAnomalyDetector:
    """ML model to detect anomalies in quantum key distribution"""
    
    def __init__(self, contamination: float = 0.1) -> None:
        self.model = IsolationForest(
            contamination=contamination,
            random_state=42
        )
        self.scaler = StandardScaler()
        self.is_trained: bool = False
    
    def extract_features(self, key_sequence: list, error_rates: list) -> np.ndarray:
        """Extract features from quantum key distribution data"""
        features = []
        
        # Statistical features from key sequence
        key_array = np.array(key_sequence)
        features.extend([
            np.mean(key_array),
            np.std(key_array),
            np.min(key_array),
            np.max(key_array),
            np.sum(key_array) / len(key_array)  # Ratio of 1s
        ])
        
        # Error rate features
        error_array = np.array(error_rates)
        features.extend([
            np.mean(error_array),
            np.std(error_array),
            np.max(error_array)
        ])
        
        return np.array(features).reshape(1, -1)
    
    def train(self, X: np.ndarray) -> None:
        """Train the anomaly detection model"""
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)
        self.is_trained = True
        logger.info("Anomaly detection model trained successfully")
    
    def predict(self, features: np.ndarray) -> int:
        """Predict if the quantum transmission is anomalous"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        features_scaled = self.scaler.transform(features)
        prediction: int = self.model.predict(features_scaled)[0]
        return prediction