import numpy as np
from typing import Callable, Tuple


def rk4_step(f: Callable, t: float, x: np.ndarray, dt: float, *args) -> np.ndarray:
    """One RK4 step for x' = f(t, x, *args)."""
    k1 = f(t, x, *args)
    k2 = f(t + 0.5 * dt, x + 0.5 * dt * k1, *args)
    k3 = f(t + 0.5 * dt, x + 0.5 * dt * k2, *args)
    k4 = f(t + dt, x + dt * k3, *args)
    return x + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)


def integrate(
    f: Callable,
    x0: np.ndarray,
    t0: float,
    tf: float,
    dt: float,
    *args
) -> Tuple[np.ndarray, np.ndarray]:
    """Integrate x' = f(t, x, *args) from t0 to tf with fixed step dt."""
    if dt <= 0:
        raise ValueError("dt must be positive.")
    if tf <= t0:
        raise ValueError("tf must be greater than t0.")

    n_steps = int(np.ceil((tf - t0) / dt))
    t = np.zeros(n_steps + 1, dtype=float)
    X = np.zeros((n_steps + 1, len(x0)), dtype=float)

    t[0] = t0
    X[0] = np.array(x0, dtype=float)

    for k in range(n_steps):
        t[k + 1] = t[k] + dt
        X[k + 1] = rk4_step(f, t[k], X[k], dt, *args)

    return t, X