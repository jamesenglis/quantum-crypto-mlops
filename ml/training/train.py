import argparse
import logging
import os
import sys
from typing import NoReturn

import joblib
import numpy as np
from sklearn.model_selection import train_test_split

# Add src to path to import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../"))

from ml.models.anomaly_detector import QuantumAnomalyDetector

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def generate_training_data(n_samples: int = 1000) -> np.ndarray:
    """Generate synthetic training data for quantum anomaly detection"""
    np.random.seed(42)

    features = []
    for _ in range(n_samples):
        # Simulate normal quantum key distribution
        key_sequence = np.random.randint(0, 2, 100)
        error_rates = np.random.normal(0.1, 0.02, 10)  # Normal QBER ~10%

        detector = QuantumAnomalyDetector()
        feature_vector = detector.extract_features(key_sequence, error_rates)
        features.append(feature_vector.flatten())

    return np.array(features)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Train quantum anomaly detection model"
    )
    parser.add_argument(
        "--n_samples", type=int, default=500, help="Number of training samples"
    )
    parser.add_argument(
        "--contamination", type=float, default=0.1, help="Contamination parameter"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="models/quantum_anomaly_detector.joblib",
        help="Output model path",
    )

    args = parser.parse_args()

    # Create models directory if it doesn't exist
    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    # Generate training data
    logger.info("Generating training data...")
    X = generate_training_data(args.n_samples)

    # Train model
    logger.info("Training anomaly detection model...")
    model = QuantumAnomalyDetector(contamination=args.contamination)
    model.train(X)

    # Save model
    joblib.dump(model, args.output)
    logger.info(f"Model saved to {args.output}")

    # Test the model
    test_features = generate_training_data(1)
    prediction = model.predict(test_features)
    status = "Anomaly" if prediction == -1 else "Normal"
    logger.info(f"Test prediction: {status}")


if __name__ == "__main__":
    main()
