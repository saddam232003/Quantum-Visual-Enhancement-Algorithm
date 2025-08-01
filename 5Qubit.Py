# STEP 1: Install Qiskit & Aer
!pip install qiskit qiskit-aer --quiet

# STEP 2: Import required libraries
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
import numpy as np
import matplotlib.pyplot as plt

# STEP 3: Define a 5-qubit visual pattern (simulated encoding)
# Example: Edge enhancement pattern — binary intensity
image = np.array([1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0])
image = image[:2**5]  # Ensure size is 2^5 = 32

# Normalize the image to get amplitude vector
amplitudes = image / np.linalg.norm(image)

# STEP 4: Build the quantum circuit
qc = QuantumCircuit(5)
qc.initialize(amplitudes, range(5))  # Load into all 5 qubits

# STEP 5: Apply superposition (Hadamard gates)
for i in range(5):
    qc.h(i)

# STEP 6: Apply CNOT chain for entanglement
for i in range(4):
    qc.cx(i, i+1)

# STEP 7: Apply feature amplification (Z gate)
qc.z(2)  # Add selective enhancement (example)

# STEP 8: Simulate final statevector
final_state = Statevector(qc)

# STEP 9: Output
print("Final 5-Qubit Quantum Statevector:")
print(final_state)

# STEP 10: Visualize circuit and state
qc.draw('mpl')
plot_bloch_multivector(final_state)
