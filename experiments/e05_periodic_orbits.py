"""E05 v0.1: forced Van der Pol oscillator, Poincare map and stroboscopic feedback.

This is a dimensionless mathematical toy model, not a model calibrated to Chisa.
Run: python experiments/e05_periodic_orbits.py
"""
from pathlib import Path
import csv
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)
MU = 1.2


def poincare_step(z, amplitude, omega, n_steps=200):
    """One forcing period using classical fixed-step RK4."""
    z = np.asarray(z, dtype=float).copy()
    period = 2.0 * np.pi / omega
    h = period / n_steps

    def rhs(t, state):
        x, y = state
        return np.array([y, MU * (1.0 - x*x) * y - x
                         + amplitude * np.cos(omega * t)])

    t = 0.0
    for _ in range(n_steps):
        k1 = rhs(t, z)
        k2 = rhs(t + h/2, z + h*k1/2)
        k3 = rhs(t + h/2, z + h*k2/2)
        k4 = rhs(t + h, z + h*k3)
        z += h * (k1 + 2*k2 + 2*k3 + k4) / 6
        t += h
    return z


def orbit(amplitude, omega, n_steps=200, transient_periods=400):
    z = np.array([2.0, 0.0])
    for _ in range(transient_periods):
        z = poincare_step(z, amplitude, omega, n_steps)
    return z


def map_jacobian(z_star, amplitude, omega, n_steps=200, eps=1e-5):
    eye = np.eye(2)
    return np.column_stack([
        (poincare_step(z_star + eps*eye[j], amplitude, omega, n_steps)
         - poincare_step(z_star - eps*eye[j], amplitude, omega, n_steps))
        / (2*eps) for j in range(2)
    ])


def place_poles_2x2(A, B, poles):
    """Single-input Ackermann formula for a controllable 2x2 pair."""
    ctrb = np.column_stack([B, A @ B])
    if abs(np.linalg.det(ctrb)) < 1e-10:
        raise ValueError("Uncontrollable linearized Poincare map")
    desired = np.poly(poles)  # [1, -(sum poles), product poles]
    phi = A @ A + desired[1]*A + desired[2]*np.eye(2)
    return np.array([[0.0, 1.0]]) @ np.linalg.inv(ctrb) @ phi


def main():
    rows = []
    convergence = []
    for amplitude in (0.3, 0.4):
        omega = 1.0
        for steps in (100, 200, 400):
            z = orbit(amplitude, omega, steps, 400)
            residual = np.linalg.norm(
                poincare_step(z, amplitude, omega, steps) - z)
            convergence.append({
                "amplitude": amplitude, "omega": omega,
                "rk4_steps_per_period": steps,
                "x_star": z[0], "y_star": z[1],
                "fixed_point_residual": residual,
            })

        z_star = orbit(amplitude, omega, 200, 400)
        P = map_jacobian(z_star, amplitude, omega, 200)
        multipliers = np.linalg.eigvals(P)
        B = np.array([0.0, 1.0])
        K = place_poles_2x2(P, B, (0.35, 0.45))
        closed = P - np.outer(B, K)
        rho_open = float(np.max(np.abs(multipliers)))
        rho_closed = float(np.max(np.abs(np.linalg.eigvals(closed))))

        z_free = z_star + np.array([0.4, -0.3])
        z_feedback = z_free.copy()
        for step in range(30):
            z_free = poincare_step(z_free, amplitude, omega, 200)
            z_feedback = poincare_step(z_feedback, amplitude, omega, 200)
            error = z_feedback - z_star
            z_feedback[1] -= float(K @ error)
            rows.append({
                "amplitude": amplitude, "omega": omega,
                "period_index": step + 1,
                "free_error_norm": np.linalg.norm(z_free-z_star),
                "feedback_error_norm": np.linalg.norm(z_feedback-z_star),
                "rho_open": rho_open, "rho_closed": rho_closed,
                "K_x": K[0], "K_y": K[1],
            })

    for filename, data in (("e05_v01_feedback.csv", rows),
                           ("e05_v01_convergence.csv", convergence)):
        with (OUT / filename).open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
    print(f"Feedback records: {len(rows)}; convergence records: {len(convergence)}")


if __name__ == "__main__":
    main()
