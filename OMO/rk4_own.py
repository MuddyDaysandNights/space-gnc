import numpy as np
from typing import Callable, Tuple

def rk4_dubstep(f: Callable, t: float, X : np.ndarray, dt: float, *args) -> np.ndarray:

    k1=f(t,X,*args)
    k2=f(t+(0.5*dt), X +(0.5*dt)*k1, *args)
    k3 = f(t+ (0.5*dt), X+ (0.5*dt*k2), *args)
    k4 = f(t+dt, X+ (dt*k3), *args)

    return X+ (dt/6.0)*(k1+ (2*k2) + (2*k3) +k4)

def application_integrate(f: Callable, x0:np.ndarray,t0:float,tf:float,dt:float, *args) -> Tuple[np.ndarray, np.ndarray]:

    # outputs t, X by integrating (f function) xdot=f(t,X,*args) from t0 to tf with dt step size and x0 IC
    # and passes *args to f

    if dt<=0:
        raise ValueError("dt must be positive")
    if tf<=t0:
        raise ValueError("tf must be greater than t0")
    
    n_steppy = int(np.ceil((tf-t0)/dt))
    # int is used to convert the np.ceil value to an integer. n_steppy is used for the window size of the simualtion
    # n = (t final - t inital) / dt)

    t= np.zeros(n_steppy+1,dtype=float)
    # creates a vector for time t
    # n_steppy+1 stores IC and all future steps
    X = np.zeros((n_steppy+1, len(x0)), dtype=float)
    # creates a matrix for the steps and each state
    # len(x0) is the number of elements in the state vector x0

    t[0]=t0
    # assigns t0 to first vector position
    X[0]=np.array(x0,dtype=float)
    # assigns x0 to the first row in the matrix to initialize the matrix and rk4 integration

    for k in range (n_steppy):
        t[k+1]= t[k]+dt
        # assigns the next time step to the next vector position
        # uses t0 and adds dt for t1 essentially
        X[k+1]=rk4_dubstep(f,t[k],X[k],dt,*args)
        # this calculates next state X1 using t0 and X0 for the set time step dt
    return t, X


    










