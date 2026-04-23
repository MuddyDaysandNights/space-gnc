import numpy as np
from typing import Tuple
from scipy.linalg import solve_continuous_are

# now doing xdot = Ax + Bu for controlled dynamics of the deputy relative to the chief
# u=-Kx
# therefore, xdot = (A-BK)x

# defining CW state matrices
# defines system
def states(n:float) -> Tuple[np.ndarray,np.ndarray]:
    # state matrix
    A= np.array([[0,0, 0, 1, 0, 0],
                [0,0, 0, 0, 1, 0],
                [0,0, 0, 0, 0, 1],
                [3*n**2,0, 0, 0, 2*n, 0], # xdd
                [0,0, 0, -2*n, 0, 0], # ydd
                [0,0, -(n**2), 0, 0, 0]], dtype=float) # xdd
    # control matrix
    B=np.array([[0, 0, 0],
               [0, 0, 0],
               [0, 0, 0],
               [1, 0, 0], #xdd
               [0, 1, 0], #ydd
               [0, 0, 1]], dtype=float) #zdd
    # if wanted to simulate no control, then make entire matrix 0
    return A,B

# designs controller
def lqr_K(A:np.ndarray,B:np.ndarray,Q:np.ndarray,R:np.ndarray) -> np.ndarray:
    # solve riccati equation for P
    P=solve_continuous_are(A,B,Q,R)
    # K = R^-1 B^T P
    # use np.linals.solve for solving for K like linear system
    # example (B.T @ P) = A_rhs
    # therefore np.linals.solve(R, A_rhs) -> RK=A_rhs and solve for K
    K=np.linalg.solve(R,B.T @ P)
    return K

# derivative function used to populate the state matrices for the closed-loop
# computes state vector Xdot using state matricies
# simulates controlled system
def con_CW_deriv(t:float,X:np.ndarray,n:float,K:np.ndarray) -> np.ndarray:
    A,B= states(n)
    u= -K @ X
    print(u)
    Xd= A @ X + B @ u
    return Xd
