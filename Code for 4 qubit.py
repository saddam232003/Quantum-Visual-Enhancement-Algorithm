# ✅ Step 1: Install Qiskit + Aer (in case it's not already)
!pip install qiskit qiskit-aer --quiet

# ✅ Step 2: Import stable modules
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
import numpy as np
import matplotlib.pyplot as plt

# ✅ Step 3: Define a 2x2 binary image (diagonal pattern)
image = np.array([1, 0, 0, 1])  # 2x2 image → 4 amplitudes
amplitudes = image / np.linalg.norm(image)  # Normalize

# ✅ Step 4: Build the quantum circuit
qc = QuantumCircuit(2)
qc.initialize(amplitudes, [0, 1])
qc.h(0)
qc.h(1)
qc.cx(0, 1)
qc.z(1)

# ✅ Step 5: Simulate the final statevector directly
final_state = Statevector(qc)

# ✅ Step 6: Print final quantum state
print("Final Quantum Statevector:")
print(final_state)

# ✅ Step 7: Visualize the circuit
qc.draw('mpl')

# ✅ Step 8: Bloch sphere plot
plot_bloch_multivector(final_state)
