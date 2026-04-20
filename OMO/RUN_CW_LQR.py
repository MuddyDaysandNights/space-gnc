import numpy as np
import matplotlib.pyplot as plt

from OMO.C_W import Altitude_Mean
from OMO.rk4_own import application_integrate
from OMO.OWN_DEMO_CON import states, lqr_K, con_CW_deriv


def main()-> None:
    # define altitude used for period calculation
    altitude = 400e3
    n = Altitude_Mean(altitude)
    T= (2.0*np.pi)/n
    print(f"{n} is the orbital angular rate")
    print(f"{T} is the orital period")

    # defines A and B matricies for n, orbital angular rate
    A,B=states(n)

    #  LQR weights
    # Q is for shrinking/converging states, the higher the Q value, the higher importance for accuracy is emphasized
    # here, LQR cost function cares more about reducing velocity error than position error
    Q=np.diag([1e-2,1e-2,1e-2,1,1,1])
    # R dictates how expensive to use control effort for ux, uy, and uz
    # higher R for given input, the controller will try to use less control input for it
    R=np.diag([1,2,5])

    K=lqr_K(A,B,Q,R)
    print(f"Gains {K}")

    # setting the I.C
    # this is defining the offset positions of the deputy, relative to chief (at [0,0,0])
    # goal is to drive deputy to zero from these I.C
    X0=np.array([100,50,20,0,0,0],dtype=float)

    dt=1.0
    tf=2.0 *T

    t,X= application_integrate(con_CW_deriv,X0,0.0,tf,dt,n,K)
    # application_integrate computes the time and matrix X for x,y,z position and their velocities
    # at every rk4 sub-step, current state is fed though the controller, computes the ->
    # control action, and the CL derivative is returned

    # con_CW_deriv computes u=-kx then returns Ax+Bu

    u_history=np.array([-K @ x for x in X])
    # this is stating that for every stored state trajectory, the control input is calculated
    print(u_history)

    x = X[:, 0]
    y = X[:, 1]
    z = X[:, 2]

    plt.figure()
    plt.plot(t, x, label="x")
    plt.plot(t, y, label="y")
    plt.plot(t, z, label="z")
    plt.xlabel("Time (s)")
    plt.ylabel("Relative position (m)")
    plt.title("Closed-loop CW relative motion")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("OMOplots/cw_lqr_xyz_vs_time.png", dpi=200)

    plt.figure()
    plt.plot(x, y, label="Trajectory")
    plt.plot(x[0], y[0], marker="o", linestyle="None", label="Start")
    plt.plot(x[-1], y[-1], marker="s", linestyle="None", label="End")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.title("Closed-loop CW trajectory")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("OMOplots/cw_lqr_xy_traj.png", dpi=200)
        
        
    plt.figure()
    plt.plot(t, u_history[:, 0], label="ux")
    plt.plot(t, u_history[:, 1], label="uy")
    plt.plot(t, u_history[:, 2], label="uz")
    plt.xlabel("Time (s)")
    plt.ylabel("Control acceleration")
    plt.title("LQR control history")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("OMOplots/cw_lqr_control_history.png", dpi=200)

    print("Saved LQR plots to OMOplots")


if __name__ == "__main__":
    main()