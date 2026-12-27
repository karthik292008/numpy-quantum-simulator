from simulator import QuantumSimulator

# 1. 2-Qubit Bell State: 1/sqrt(2) * (|00> + |11>)
bell = QuantumSimulator(num_qubits=2)
bell.h(0)
bell.cnot(0, 1)
print("2-Qubit Bell State (1000 shots):", bell.measure(shots=1000))

# 2. 3-Qubit Entangled GHZ State + Phase Gate: 1/sqrt(2) * (|000> + i|111>)
ghz = QuantumSimulator(num_qubits=3)
ghz.h(0)
ghz.s(0)
ghz.cnot(0, 1)
ghz.cnot(0, 2)
print("3-Qubit GHZ State (1000 shots):", ghz.measure(shots=1000))
