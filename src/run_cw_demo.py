import numpy as np
import matplotlib.pyplot as plt

from src.cw import mean_motion_from_altitude, cw_derivatives
from src.rk4 import integrate


def run_case(name, X0, n, tf, dt):
    t, X = integrate(cw_derivatives, X0, 0.0, tf, dt, n)

    x = X[:, 0]
    y = X[:, 1]
    z = X[:, 2]

    # position vs time
    plt.figure()
    plt.plot(t, x, label="x")
    plt.plot(t, y, label="y")
    plt.plot(t, z, label="z")
    plt.xlabel("Time (s)")
    plt.ylabel("Relative Position (m)")
    plt.title(name)
    plt.legend()
    plt.grid()

    plt.savefig(f"results/plots/{name}_xyz_vs_time.png", dpi=200)
    plt.close()

    # xy trajectory
    plt.figure()
    plt.plot(y, x)
    plt.xlabel("y (m)")
    plt.ylabel("x (m)")
    plt.title(name + " trajectory")
    plt.grid()

    plt.savefig(f"results/plots/{name}_xy_traj.png", dpi=200)
    plt.close()

    print(f"Saved plots for {name}")


def main():

    alt_m = 400e3
    n = mean_motion_from_altitude(alt_m)

    T = 2 * np.pi / n
    tf = 2 * T
    dt = 1.0

    # CASE 1: radial offset
    X0 = np.array([100, 0, 0, 0, 0, 0], dtype=float)
    run_case("radial_offset", X0, n, tf, dt)

    # CASE 2: along-track velocity
    X0 = np.array([0, 0, 0, 0, 0.05, 0], dtype=float)
    run_case("along_track_velocity", X0, n, tf, dt)

    # CASE 3: cross-track displacement
    X0 = np.array([0, 0, 100, 0, 0, 0], dtype=float)
    run_case("cross_track_offset", X0, n, tf, dt)


if __name__ == "__main__":
    main()