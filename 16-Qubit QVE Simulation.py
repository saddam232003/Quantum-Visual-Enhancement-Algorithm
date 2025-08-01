# 16-Qubit Feature Mapping Circuit (symbolic)
from qiskit import QuantumCircuit
import numpy as np

# Simulate mock feature pattern (sparse corners or diagonal)
image16 = np.zeros(2**16)
image16[0] = 1
image16[15] = 1
image16[240] = 1
image16[65535] = 1
amplitudes16 = image16 / np.linalg.norm(image16)

# Build circuit
qc16 = QuantumCircuit(16)
qc16.initialize(amplitudes16, range(16))

# Apply Hadamards
for i in range(16):
    qc16.h(i)

# Entangle using pairwise CNOTs for pattern structure
for i in range(0, 15, 2):
    qc16.cx(i, i+1)

# Phase shifts to mimic feature focus
for i in [4, 8, 12]:
    qc16.z(i)

print("✅ 16-Qubit Corner Detection Circuit (symbolic).")
qc16.decompose().draw('mpl')
