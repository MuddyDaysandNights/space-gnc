import numpy as np
import matplotlib.pyplot as plt

from OMO.C_W import Altitude_Mean, WC_derivates
from OMO.rk4_own import application_integrate

def case_running(name, X0,n,tf,dt):
    t,X= application_integrate(WC_derivates,X0,0.0,tf,dt,n)
    x=X[:,0]
    # extract entire column, zeroth row (for entire x history over time)
    y=X[:,1]
        # extract entire column, first row (for entire y history over time)
    z=X[:,2]
        # extract entire column, second row (for entire z history over time)

    # this will be used to plot time history of states and postion change over time 

    # plotting position vs time

    plt.figure()
    plt.plot(t,x,label="x")
    plt.plot(t,y,label="y")
    plt.plot(t,z,label="z")
    plt.xlabel("TIme [s]")
    plt.ylabel("Relative Position [m]")
    plt.title(name)
    plt.legend()
    plt.grid()
    plt.savefig(f"OMOplots/{name}_xyz_vs_time.png",dpi=200)
    plt.close()

    # xy trajectory plane view

    plt.figure()
    plt.plot(x,y)
    plt.xlabel("x [m]")
    plt.ylabel("y [m]")
    plt.title(name + "trajectory")
    plt.legend()
    plt.grid()
    plt.savefig(f"OMOplots/{name}_x_vs_y.png",dpi=200)
    plt.close()

    print(f"Saved plots for {name}")

def main():
        altitude_set= 400e3
        n_mean=Altitude_Mean(altitude_set)

        #period for one full rotation
        T=(2*np.pi)/n_mean
        tf=2*T
        # sets the final time for two full rotations (orbits)

        dt=1.0
        # time step per second for analysis

        # case 1
        X0 = np.array([150,0,0,0,0,0],dtype=float)
        case_running("radial_offset",X0,n_mean,tf,dt)

        # case 2
        X0 = np.array([20,30,0,0.3,0.5,0],dtype=float)
        case_running("along_track_velocity",X0,n_mean,tf,dt)

        # case 3
        X0 = np.array([0,0,100,0.1,0.3,0],dtype=float)
        case_running("cross_track_offset",X0,n_mean,tf,dt)

if __name__ == "__main__":
    main()








