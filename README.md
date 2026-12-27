# N-Qubit Statevector Quantum Simulator (NumPy)

A pure Python and NumPy statevector simulator built from first principles to model \(N\)-qubit quantum circuits without external quantum frameworks.

## Features
- **Arbitrary \(N\)-Qubit Registers:** Initializes \(\vert{}00\dots0\rangle\) statevectors of dimension \(2^N \times 1\).
- **Single-Qubit Gate Library:** Supports Pauli (\(X, Y, Z\)), Hadamard (\(H\)), and Phase (\(S, T\)) gates scaled to any target qubit via sequential Kronecker products (\(\otimes\)).
- **Multi-Qubit Entanglement:** Implements arbitrary control-target `CNOT` gates using projector decomposition:
  \[\text{CNOT}_{c, t} = (\vert{}0\rangle\langle 0\vert{}_c \otimes I_t) + (\vert{}1\rangle\langle 1\vert{}_c \otimes X_t)\]
- **Projective Measurement:** Computes Born-rule probabilities (\(P(i) = \vert{}\alpha_i\vert{}^2\)) and simulates multi-shot measurement collapse.

## Quick Start
```bash
pip install numpy
python demo_bell_ghz.py
## Sample Output
'''text
2-Qubit Bell State (1000 shots): {'00': 474, '11': 526}
3-Qubit GHZ State (1000 shots): {'000': 497, '111': 503}
'''