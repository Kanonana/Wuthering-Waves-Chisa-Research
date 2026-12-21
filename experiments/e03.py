import csv
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

# Saturated damage model:
# dr/dt = u - 0.5 r - 0.3 r^3 + eta d r
# dd/dt = [r - 1]_+^2 (1 - d) - d
# Parameters eta in {0,1,3,5}, u in {0.5,1,1.5,2}.
OUT = Path(__file__).resolve().parents[1] / "results"
OUT.mkdir(parents=True, exist_ok=True)
rows = []

for eta in (0, 1, 3, 5):
    for drive in (0.5, 1, 1.5, 2):
        def equilibrium_function(r):
            z = max(0.0, r - 1.0) ** 2
            return 0.5 * r + 0.3 * r**3 - eta * r * z / (1.0 + z) - drive

        grid = np.linspace(0, 10, 10001)
        for lo, hi in zip(grid[:-1], grid[1:]):
            if equilibrium_function(lo) * equilibrium_function(hi) < 0:
                r = brentq(equilibrium_function, lo, hi)
                z = max(0.0, r - 1.0) ** 2
                damage = z / (1.0 + z)

                # Jacobian of the two-state system at the equilibrium.
                jacobian = np.array([
                    [-0.5 - 0.9 * r**2 + eta * damage, eta * r],
                    [2 * max(0.0, r - 1.0) * (1.0 - damage), -1.0 - z],
                ])
                eigenvalues = np.linalg.eigvals(jacobian)
                max_real = float(np.max(eigenvalues.real))
                rows.append({
                    "eta": eta,
                    "u": drive,
                    "r": r,
                    "d": damage,
                    "max_real_eigenvalue": max_real,
                    "stable": int(max_real < 0),
                })

with (OUT / "e03.csv").open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Equilibria found: {len(rows)}")
for row in rows:
    if row["eta"] == 5 and row["u"] == 0.5:
        print(row)
