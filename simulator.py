import numpy as np
class QuantumSimulator:
    """A pure Python + Numpy statevector simulator for N-qubit quantum circuits."""
    #Standard 2x2 single-qubit unitary gate matrices

    Gate = {
        "I" : np.eye(2, dtype = complex),
        "X" : np.array([[0, 1], [1, 0]], dtype = complex),
        "Y" : np.array([[0, -1j], [1j, 0]], dtype = complex),
        "Z" : np.array([[1, 0], [0, -1]], dtype = complex),
        "H" : (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype = complex),
        "S" : np.array([[1, 0], [0, 1j]], dtype = complex),
        "T" : np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype = complex),
    }

    def __init__(self, num_qubits: int):
        self.num_qubits = num_qubits
        #initialize state to |000....0> (vector of length 2^N with 1 at index 0)
        self.state = np.zeros(2**num_qubits, dtype = complex)
        self.state[0] = 1.0 + 0.0j
    def apply_gate(self, gate_name : str):
        """Applies a single-qubit gate to a 1-qubit statevector."""
        self.state = self.Gate[gate_name] @ self.state
    def get_probabilities(self) -> np.ndarray:
        """Returns Born-rule probabilities |amplitude|^2. """
        return np.abs(self.state) ** 2
if __name__ == "__main__":
        sim = QuantumSimulator(1)
        sim.apply_gate("H")
        print("probabilities:", sim.get_probabilities())