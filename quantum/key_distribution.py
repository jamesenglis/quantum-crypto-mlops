import hashlib
import logging
import warnings
from typing import Any, Dict, List, Tuple  # Make sure Any is imported

import numpy as np

# Qiskit imports with compatibility for different versions
try:
    # Try new Qiskit structure (version >= 1.0)
    from qiskit import QuantumCircuit
    from qiskit_aer import Aer

    print("✅ Using Qiskit Aer standalone package")
except ImportError:
    try:
        # Fallback to old structure (version < 1.0)
        from qiskit import Aer, QuantumCircuit

        print("✅ Using legacy Qiskit imports")
    except ImportError:
        # Final fallback
        from qiskit import QuantumCircuit

        Aer = None
        print("⚠️  Aer simulator not available, using fallback mode")

# Suppress warnings
warnings.filterwarnings("ignore")

logger = logging.getLogger(__name__)


class BB84Protocol:
    """
    BB84 Quantum Key Distribution Protocol Implementation
    Step-by-step simulation of quantum key exchange
    """

    def __init__(self, key_length: int = 256):
        self.key_length = key_length
        self.basis = ["+", "x"]  # Rectilinear and diagonal bases
        self.backend = Aer.get_backend("qasm_simulator")

    def generate_quantum_bits(self) -> Tuple[List[int], List[str]]:
        """
        Step 1: Generate random bits and bases for quantum transmission

        Returns:
            Tuple of (bits, bases) where:
            - bits: List of 0s and 1s
            - bases: List of '+' (rectilinear) or 'x' (diagonal)
        """
        print("🔑 Step 1: Generating quantum bits and bases...")
        bits = np.random.randint(0, 2, self.key_length).tolist()
        bases = np.random.choice(self.basis, self.key_length).tolist()

        print(f"   Generated {len(bits)} bits: {bits[:10]}...")
        print(f"   Generated {len(bases)} bases: {bases[:10]}...")
        return bits, bases

    def create_quantum_circuit(self, bit: int, basis: str) -> QuantumCircuit:
        """
        Step 2: Create quantum circuit for single qubit

        Args:
            bit: 0 or 1
            basis: '+' for rectilinear, 'x' for diagonal

        Returns:
            QuantumCircuit with encoded qubit
        """
        qc = QuantumCircuit(1, 1)  # 1 qubit, 1 classical bit

        if bit == 1:
            qc.x(0)  # Apply X gate for |1⟩

        if basis == "x":
            qc.h(0)  # Apply Hadamard for diagonal basis

        qc.measure(0, 0)
        return qc

    def simulate_quantum_measurement(
        self, bit: int, sender_basis: str, receiver_basis: str
    ) -> int:
        """
        Step 3: Simulate quantum measurement with basis matching

        Returns:
            Measured bit (0 or 1)
        """
        if sender_basis == receiver_basis:
            # Same basis - measurement gives original bit
            return bit
        else:
            # Different basis - random result (50/50)
            return np.random.randint(0, 2)

    def measure_quantum_bits(
        self, bits: List[int], sender_bases: List[str], receiver_bases: List[str]
    ) -> List[int]:
        """
        Step 4: Measure all quantum bits with receiver's bases
        """
        print("📡 Step 4: Measuring quantum bits...")
        measured_bits = []

        for i, (bit, s_basis, r_basis) in enumerate(
            zip(bits, sender_bases, receiver_bases)
        ):
            measured_bit = self.simulate_quantum_measurement(bit, s_basis, r_basis)
            measured_bits.append(measured_bit)

            if i < 5:  # Show first 5 measurements for demo
                basis_match = "✓" if s_basis == r_basis else "✗"
                print(
                    f"   Bit {i}: {bit} | Bases: {s_basis}→{r_basis} {basis_match} → {measured_bit}"
                )

        return measured_bits

    def sift_keys(
        self,
        sender_bases: List[str],
        receiver_bases: List[str],
        measured_bits: List[int],
    ) -> List[int]:
        """
        Step 5: Sift keys - keep only bits where bases match
        """
        print("🔍 Step 5: Sifting keys (keeping matching bases)...")
        sifted_key = []

        for i, (s_basis, r_basis, bit) in enumerate(
            zip(sender_bases, receiver_bases, measured_bits)
        ):
            if s_basis == r_basis:
                sifted_key.append(bit)

        print(f"   Original bits: {len(measured_bits)}")
        print(f"   Sifted key length: {len(sifted_key)}")
        print(f"   Sifted key (first 10): {sifted_key[:10]}")

        return sifted_key

    def estimate_error_rate(
        self, test_bits: List[int], original_bits: List[int]
    ) -> float:
        """
        Step 6: Estimate Quantum Bit Error Rate (QBER)
        """
        if len(test_bits) != len(original_bits):
            raise ValueError("Bit sequences must have same length")

        errors = sum(1 for a, b in zip(test_bits, original_bits) if a != b)
        qber = errors / len(test_bits)

        print(f"📊 Step 6: Error estimation")
        print(f"   Errors: {errors}/{len(test_bits)}")
        print(f"   QBER: {qber:.2%}")

        return qber

    def perform_privacy_amplification(
        self, raw_key: List[int], security_parameter: int = 128
    ) -> List[int]:
        """
        Step 7: Privacy amplification using hash function
        """
        print("🛡️  Step 7: Performing privacy amplification...")

        # Convert bit list to bytes
        key_bytes = bytes(
            int("".join(map(str, raw_key[i : i + 8])), 2)
            for i in range(0, len(raw_key), 8)
        )

        # Hash for privacy amplification
        hashed = hashlib.sha256(key_bytes).digest()

        # Convert back to bit list
        final_key = []
        for byte in hashed:
            final_key.extend([(byte >> i) & 1 for i in range(7, -1, -1)])

        print(f"   Raw key length: {len(raw_key)} bits")
        print(f"   Final key length: {len(final_key)} bits")
        print(f"   Final key (hex): {hashlib.sha256(key_bytes).hexdigest()}")

        return final_key[:security_parameter]

    def generate_key(self) -> Dict[str, Any]:
        """
        Complete BB84 protocol execution
        """
        print("🚀 Starting BB84 Quantum Key Distribution Protocol\n")

        # Step 1: Alice generates quantum bits
        alice_bits, alice_bases = self.generate_quantum_bits()

        # Step 2: Bob generates random bases for measurement
        bob_bases = np.random.choice(self.basis, self.key_length).tolist()
        print(f"🔑 Step 2: Bob's random bases: {bob_bases[:10]}...")


original_bits = [alice_bits[i] for i, (s, r) in enumerate(zip(alice_bases, bob_bases)) if s == r][:test_size]

        # Step 5: Sift keys
        sifted_key = self.sift_keys(alice_bases, bob_bases, bob_bits)

        # Step 6: Error estimation (using subset of bits)
        test_size = min(20, len(sifted_key) // 2)
        if test_size > 0:
            test_bits = sifted_key[:test_size]
            original_bits = [
                alice_bits[i]
                for i, (s, r) in enumerate(zip(alice_bases, bob_bases))
                if s == r
            ][:test_size]
            qber = self.estimate_error_rate(test_bits, original_bits)
        else:
            qber = 0.0

        # Step 7: Privacy amplification
        final_key = self.perform_privacy_amplification(sifted_key)

        print(f"   Final key (hex): {hashlib.sha256(key_bytes).hexdigest()}")
        print(f"\n🎉 BB84 Protocol Completed!")
        print(f"   Final secure key: {len(final_key)} bits")

        return {
            "final_key": final_key,
            "final_key_hex": hashlib.sha256(bytes(final_key)).hexdigest(),
            "sifted_key_length": len(sifted_key),
            "qber": qber,
            "success": qber < 0.11,  # Typical QBER threshold
        }


class E91Protocol:
    """E91 Protocol using quantum entanglement."""


    def __init__(self):
         """Initialize E91 protocol with quantum backend."""
        self.backend = Aer.get_backend("qasm_simulator")

    def create_entangled_pair(self) -> QuantumCircuit:
        """Create entangled Bell state"""
        qc = QuantumCircuit(2, 2)
        qc.h(0)  # Hadamard on first qubit
        qc.cx(0, 1)  # CNOT creates entanglement
        return qc

    def generate_entangled_keys(self, num_pairs: int = 100) -> Dict:
        """Generate keys using entangled pairs"""
        print("🔗 Starting E91 Entanglement-based Protocol")

        results = {"alice_bits": [], "bob_bits": [], "correlation": 0.0}

        for i in range(num_pairs):
            # Create entangled pair
            qc = self.create_entangled_pair()
            # Add random measurements
            # (Simplified implementation)

        return results


# Add this at the very end of the file
if __name__ == "__main__":
    """
    Test the BB84 protocol when this file is run directly
    """
    print("🧪 Testing BB84 Protocol Directly")
    print("=" * 50)

    # Create BB84 protocol instance
    bb84 = BB84Protocol(key_length=64)

    # Generate a quantum key
    result = bb84.generate_key()

    print("\n" + "=" * 50)
    print("📊 TEST RESULTS:")
    print(f"✅ Final key length: {len(result['final_key'])} bits")
    print(f"✅ QBER: {result['qber']:.2%}")
    print(f"✅ Success: {result['success']}")
    print(f"✅ Key fingerprint: {result['final_key_hex'][:32]}...")
    print("=" * 50)
