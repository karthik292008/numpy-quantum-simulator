import numpy as np


class QuantumSimulator:
    """A pure Python + NumPy statevector simulator for N-qubit quantum circuits."""

    # Standard 2x2 single-qubit unitary gate matrices
    GATES = {
        "I": np.eye(2, dtype=complex),
        "X": np.array([[0, 1], [1, 0]], dtype=complex),
        "Y": np.array([[0, -1j], [1j, 0]], dtype=complex),
        "Z": np.array([[1, 0], [0, -1]], dtype=complex),
        "H": (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex),
        "S": np.array([[1, 0], [0, 1j]], dtype=complex),
        "T": np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype=complex),
    }

    def __init__(self, num_qubits: int):
        self.num_qubits = num_qubits
        # Initialize state to |00...0> (vector of length 2^N with 1 at index 0)
        self.state = np.zeros(2**num_qubits, dtype=complex)
        self.state[0] = 1.0 + 0.0j

    def _expand_single_gate(self, gate: np.ndarray, target: int) -> np.ndarray:
        """Builds a 2^N x 2^N matrix applying `gate` to `target` and I to all others."""
        ops = [
            gate if i == target else self.GATES["I"]
            for i in range(self.num_qubits)
        ]
        full_operator = ops[0]
        for op in ops[1:]:
            full_operator = np.kron(full_operator, op)
        return full_operator

    def apply_gate(self, gate_name: str, target: int):
        """Applies a single-qubit gate (H, X, Y, Z, S, T) to the target qubit."""
        if not 0 <= target < self.num_qubits:
            raise ValueError(
                f"Target qubit {target} out of range for {self.num_qubits} qubits."
            )
        operator = self._expand_single_gate(self.GATES[gate_name], target)
        self.state = operator @ self.state

    # Convenience methods for clean circuit syntax
    def h(self, target: int):
        self.apply_gate("H", target)

    def x(self, target: int):
        self.apply_gate("X", target)

    def z(self, target: int):
        self.apply_gate("Z", target)

    def s(self, target: int):
        self.apply_gate("S", target)

    def t(self, target: int):
        self.apply_gate("T", target)

    def cnot(self, control: int, target: int):
        """Applies a CNOT gate between ANY control and target qubit in an N-qubit system."""
        if control == target or not (
            0 <= control < self.num_qubits and 0 <= target < self.num_qubits
        ):
            raise ValueError("Invalid control or target qubit indices.")

        # Projection matrices |0><0| and |1><1|
        P0 = np.array([[1, 0], [0, 0]], dtype=complex)
        P1 = np.array([[0, 0], [0, 1]], dtype=complex)

        # CNOT = (|0><0|_c ⊗ I_t) + (|1><1|_c ⊗ X_t)
        term0_ops = []
        term1_ops = []
        for i in range(self.num_qubits):
            if i == control:
                term0_ops.append(P0)
                term1_ops.append(P1)
            elif i == target:
                term0_ops.append(self.GATES["I"])
                term1_ops.append(self.GATES["X"])
            else:
                term0_ops.append(self.GATES["I"])
                term1_ops.append(self.GATES["I"])

        op0, op1 = term0_ops[0], term1_ops[0]
        for o0, o1 in zip(term0_ops[1:], term1_ops[1:]):
            op0 = np.kron(op0, o0)
            op1 = np.kron(op1, o1)

        self.state = (op0 + op1) @ self.state

    def get_probabilities(self) -> np.ndarray:
        """Returns exact Born-rule probabilities |amplitude|^2 for all 2^N basis states."""
        return np.abs(self.state) ** 2

    def measure(self, shots: int = 1000) -> dict:
        """Simulates `shots` projective measurements and returns outcome counts."""
        probs = self.get_probabilities()
        # Generate binary labels: ['00', '01', '10', '11'] for N=2
        labels = [
            format(i, f"0{self.num_qubits}b") for i in range(2**self.num_qubits)
        ]
        samples = np.random.choice(labels, size=shots, p=probs)
        values, counts = np.unique(samples, return_counts=True)
        return {str(v): int(c) for v, c in zip(values, counts)}



