import numpy as np

R_EARTH= 6371e3 # meters
MU_EARTH = 3.986e14

def Altitude_Mean(altitude:float) -> float:

    altt = R_EARTH + float(altitude)

    return np.sqrt(MU_EARTH/altt**3)

nsky=Altitude_Mean(400e3)
 # orbital angular rate 

print(nsky)

def WC_derivates(t: float, X :np.ndarray,n:float) -> np.ndarray:

    x,y,z,xdot,ydot,zdot = X

    xdd= 2.0*n*ydot+3.0*(n**2)*x
    # x2dot = 2nydot+3n^2x

    ydd = -2.0*n*xdot
    # y2dot = -2nxdot

    zdd = -(n**2)*z
    # z2dot = -n^2z

    return np.array([xdot,ydot,zdot,xdd,ydd,zdd],dtype=float)

# print(WC_derivates(0.0,np.array([1.0,0.0,2.0,0.0,1.0,1.0]),1.0))
# this print above is to serve as a check
