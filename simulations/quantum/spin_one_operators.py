
"""Inspect spectra and identities of dimensionless spin-1 operators."""
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from triadic.quantum.spin_one import spin_one_operators, spin_squared  # noqa: E402

for name, operator in zip(("Sx", "Sy", "Sz"), spin_one_operators()):
    print(f"{name} =\n{operator}")
    print(f"Eigenvalues: {np.linalg.eigvalsh(operator)}\n")

print("S^2 =\n", spin_squared())
print("Expected dimensionless Casimir: 2 * I_3")
