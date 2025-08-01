# Quantum Visual Enhancement (QVE) - 12 & 16 Qubit Simulation

## Overview
These symbolic Qiskit simulations implement QVE-style pipelines on 12- and 16-qubit circuits, encoding spatial features of images (edges, corners) and enhancing them using quantum interference.

## 12-Qubit Circuit
- Encodes structured image via amplitude encoding
- Applies H⊗12 superposition
- Uses sequential CNOT entanglement
- Z-gates simulate phase enhancement at feature positions

## 16-Qubit Circuit
- Uses sparse initialization (e.g., 4-pixel corner pattern)
- Hadamard gates for pixel parallelism
- Pairwise entanglement using CNOTs
- Z-gates reinforce high-frequency areas (e.g., corners)

## Limitations
- No full statevector display (due to exponential size: 2¹² = 4,096; 2¹⁶ = 65,536)
- Symbolic/structure-only for performance and memory efficiency

## Future Work
- Use sampling/measurement with noise modeling (NISQ)
- Modular pattern oracle design (U_f)
- Integration with classical preprocessors (CNN + QVE hybrid)

Author Muhammad Saddam Khokhar