"""
Quantum Cryptography Module
BB84 and E91 protocol implementations for quantum key distribution
"""

__version__ = "0.1.0"
__author__ = "James English"

from .encryption import QuantumEncryption
from .key_distribution import BB84Protocol, E91Protocol

__all__ = ["BB84Protocol", "E91Protocol", "QuantumEncryption"]
