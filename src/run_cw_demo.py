import numpy as np
import matplotlib.pyplot as plt

from src.cw import mean_motion_from_altitude, cw_derivatives
from src.rk4 import integrate


def main() -> None:
    # Orbit setup
    alt_m = 400e3
    n = mean_motion_from_altitude(alt_m)
    T = 2.0 * np.pi / n

    # Sim setup
    dt = 1.0
    tf = 2.0 * T  # simulate 2 orbits

    # State: [x, y, z, xdot, ydot, zdot] in meters and m/s
    X0 = np.array([100.0, 0.0, 0.0,   0.0, 0.0, 0.0], dtype=float)

    t, X = integrate(cw_derivatives, X0, 0.0, tf, dt, n)

    x, y, z = X[:, 0], X[:, 1], X[:, 2]

    # Plot 1: components vs time
    plt.figure()
    plt.plot(t, x, label="x (radial)")
    plt.plot(t, y, label="y (along-track)")
    plt.plot(t, z, label="z (cross-track)")
    plt.xlabel("Time (s)")
    plt.ylabel("Relative position (m)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/plots/cw_xyz_vs_time.png", dpi=200)

    # Plot 2: x-y trajectory
    plt.figure()
    plt.plot(y, x)
    plt.xlabel("y (m)")
    plt.ylabel("x (m)")
    plt.title("CW Relative Trajectory (x-y plane)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("results/plots/cw_xy_traj.png", dpi=200)

    print("Saved plots to results/plots/")


if __name__ == "__main__":
    main()