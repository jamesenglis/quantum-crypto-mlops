#!/usr/bin/env python3
"""
Complete demo of Quantum Cryptography MLOps Project
"""

import os
import sys

# Add the src directory to Python path - FIXED PATH
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


def main():
    print("=" * 70)
    print("        QUANTUM CRYPTOGRAPHY MLOPS - COMPLETE DEMO")
    print("=" * 70)

    # Part 1: Quantum Key Distribution
    print("\n1. 🔑 QUANTUM KEY DISTRIBUTION (BB84 PROTOCOL)")
    print("-" * 50)

    try:
        from src.quantum import BB84Protocol

        bb84 = BB84Protocol(key_length=128)
        qkd_result = bb84.generate_key()

        if not qkd_result["success"]:
            print("❌ QKD failed - QBER too high!")
            return

        print(f"✅ QKD successful! Key length: {len(qkd_result['final_key'])} bits")
        print(f"📊 QBER: {qkd_result['qber']:.2%}")

    except ImportError as e:
        print(f"❌ BB84Protocol import failed: {e}")
        return

    # Part 2: Quantum Encryption
    print("\n2. 🔒 QUANTUM ENCRYPTION")
    print("-" * 50)

    try:
        from src.quantum import QuantumEncryption

        encryption = QuantumEncryption()
        encryption.initialize_encryption(qkd_result["final_key"])

        secret_message = "The quantum cat is both encrypted and decrypted! 🐱🔐"
        print(f"📝 Original message: {secret_message}")

        encrypted = encryption.encrypt_message(secret_message)
        print(f"🔒 Encrypted message: {encrypted[:50]}...")

        decrypted = encryption.decrypt_message(encrypted)
        print(f"🔓 Decrypted message: {decrypted}")

        # Verify encryption worked
        if secret_message == decrypted:
            print("✅ Encryption/Decryption successful!")
        else:
            print("❌ Encryption failed!")
            return

    except ImportError as e:
        print(f"❌ QuantumEncryption import failed: {e}")
        print("💡 Create src/quantum/encryption.py to enable this feature")
    except Exception as e:
        print(f"❌ Encryption error: {e}")

    # Part 3: ML Anomaly Detection
    print("\n3. 🤖 ML ANOMALY DETECTION")
    print("-" * 50)

    try:
        from src.ml.models.anomaly_detector import QuantumAnomalyDetector

        detector = QuantumAnomalyDetector()

        # Simulate features for testing
        test_key_sequence = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1] * 10  # 100 bits
        test_error_rates = [0.08, 0.09, 0.11, 0.10, 0.12, 0.09, 0.10, 0.11, 0.10, 0.09]

        features = detector.extract_features(test_key_sequence, test_error_rates)
        print(f"📊 Extracted features shape: {features.shape}")
        print(f"   Features: {[f'{x:.3f}' for x in features.flatten()]}")

        print("💡 Note: Train the model with: python -m src.ml.training.train")

    except ImportError as e:
        print(f"❌ QuantumAnomalyDetector import failed: {e}")
        print("💡 Make sure src/ml/models/anomaly_detector.py exists")
    except Exception as e:
        print(f"❌ ML error: {e}")

    print("\n" + "=" * 70)
    print("🎉 DEMO COMPLETED!")
    print("=" * 70)


if __name__ == "__main__":
    main()
