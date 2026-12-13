
"""Plot the reference threefold planar configuration."""
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from triadic.geometry.ternary import threefold_unit_vectors  # noqa: E402

vectors = threefold_unit_vectors()
fig, ax = plt.subplots(figsize=(7, 7))
for index in range(3):
    ax.quiver(0, 0, vectors[0, index], vectors[1, index],
              angles="xy", scale_units="xy", scale=1, label=f"u{index + 1}")
ax.axhline(0, linewidth=0.7)
ax.axvline(0, linewidth=0.7)
ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), xlabel="x", ylabel="y",
       title="Threefold planar configuration")
ax.set_aspect("equal")
ax.grid(True, alpha=0.3)
ax.legend()
plt.show()
