"""
Quantum-enhanced encryption using generated keys
"""

import base64
import hashlib
from typing import List

from cryptography.fernet import Fernet


class QuantumEncryption:
    """Encryption using quantum-generated keys"""

    def __init__(self):
        self.fernet = None

    def key_to_fernet_key(self, quantum_bits: List[int]) -> bytes:
        """Convert quantum bit list to Fernet-compatible key"""
        # Convert bits to bytes
        bit_string = "".join(str(bit) for bit in quantum_bits)

        # Pad to multiple of 8
        while len(bit_string) % 8 != 0:
            bit_string += "0"

        # Convert to bytes and hash
        key_bytes = bytes(
            int(bit_string[i : i + 8], 2) for i in range(0, len(bit_string), 8)
        )

        # Use SHA256 to get 32-byte key
        hashed_key = hashlib.sha256(key_bytes).digest()
        return base64.urlsafe_b64encode(hashed_key)

    def initialize_encryption(self, quantum_key: List[int]):
        """Initialize encryption with quantum key"""
        fernet_key = self.key_to_fernet_key(quantum_key)
        self.fernet = Fernet(fernet_key)
        print(f"🔒 Encryption initialized with quantum key")
        print(f"   Key fingerprint: {hashlib.sha256(fernet_key).hexdigest()[:16]}...")

    def encrypt_message(self, message: str) -> str:
        """Encrypt message using quantum key"""
        if not self.fernet:
            raise ValueError(
                "Encryption not initialized. Call initialize_encryption first."
            )

        encrypted = self.fernet.encrypt(message.encode())
        return encrypted.decode()

    def decrypt_message(self, encrypted_message: str) -> str:
        """Decrypt message using quantum key"""
        if not self.fernet:
            raise ValueError(
                "Encryption not initialized. Call initialize_encryption first."
            )

        decrypted = self.fernet.decrypt(encrypted_message.encode())
        return decrypted.decode()
