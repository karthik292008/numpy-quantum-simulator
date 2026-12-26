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
    def expand_single_gate(self, gate : np.ndarray, target : int):
         """Builds a 2^N x 2^N matrix applying 'gate' to 'target' and I to all others."""
         ops = [
              gate if i == target else self.Gate["I"]
              for i in range(self.num_qubits)
         ]
         full_operator = ops[0]
         for op in ops[1:]:
              full_operator = np.kron(full_operator, op)
              return full_operator
    def apply_gate(self, gate_name : str, target: int):
        """Applies a single-qubit gate to a 1-qubit statevector."""
        if not 0 <= target < self.num_qubits:
             raise ValueError(
                  f"Target qubit {target} out of range for {self.num_qubits} qubits."
             )
        operator = self.expand_single_gate(self.Gate[gate_name], target)
        self.state = operator @ self.state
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
    def get_probabilities(self) -> np.ndarray:
        """Returns Born-rule probabilities |amplitude|^2. """
        return np.abs(self.state) ** 2
if __name__ == "__main__":
        sim = QuantumSimulator(2)
        sim.h(0)
        print("2-Qubit probabilities:", sim.get_probabilities())