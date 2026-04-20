# Clohessy–Wiltshire Relative Motion Simulator

This project is intended to implement a Python simulation of spacecraft relative motion using the Clohessy–Wiltshire (Hill) equations. The model describes the motion of a deputy spacecraft relative to a chief spacecraft in circular orbit.

The project includes:
- an uncontrolled relative motion simulator,
- a custom Runge–Kutta 4th order (RK4) integrator,
- and a controlled closed-loop version using linear quadratic regulator (LQR) state feedback.

This project was developed as part of a guidance, navigation, and control (GNC) self-learning effort focused on orbital mechanics, relative motion, and spacecraft control.

---

# Physics Model

The Clohessy–Wiltshire equations describe relative motion in the Hill reference frame. These equations describe an idealized situation how one the deputy spacecraft behaves relative to the chief spacecraft:

x'' − 2n y' − 3n² x = 0  
y'' + 2n x' = 0  
z'' + n² z = 0

where:

x : radial direction, pointing away from Earth through the chief spacecraft  
y : along-track direction, tangent to the chief spacecraft
z : cross-track direction, normal to the orbital plane   
n : mean motion of the chief spacecraft

Mean motion is computed from orbital altitude using

n = sqrt( μ / r³ )

where μ is Earth's gravitational parameter. The n parameter is the orbital
angular rate.

---

# Numerical Integration

The system is integrated using a custom RK4 integrator implemented in:
OMO/rk4_own.py


The solver propagates the state vector

[x, y, z, ẋ, ẏ, ż]

with a fixed timestep. These states represent relative position and relative velocity in the Hill frame.

---

# Control Implementation

The controlled version of the project uses continuous-time state-space CW dynamics:

Ẋ = Ax + Bu

with LQR state feedback:

u = −Kx

This extends the relative motion simulation from passive orbital drift to active closed-loop regulation of the deputy spacecraft back toward the chief.

The control implementation is contained in:

`OMO/OWN_DEMO_CON.py`

---

# Project Structure
space-gnc
│
├── OMO
│ ├── C_W.py # Clohessy–Wiltshire dynamics
│ ├── rk4_own.py # RK4 integrator
│ └── RUN_OWN_DEMO_UN.py # Simulation script/settings for uncontrolled deputy
| └── OWN_DEMO_CON.py # Script for setting up controlled deputy 
| └── RUN_CW_LQR.py # Simulation script/settings for controlled deputy
│
├── OMOplots
│ └── Generated plots
│
├── requirements.txt
└── README.md


---

# Installation

Create the Python environment:
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt


---

# Running the Simulation

Run the uncontrolled CW demo:
python -m OMO.RUN_OWN_DEMO_UN

Run the controlled CW demo:
python -m OMO.RUN_CW_LQR

The script simulates mutiple deputy spacecraft scenarios relative from the chief spacecraft in a 400 km circular orbit.

Generated plots are saved to: OMOplots/

The simulation generates:

# Relative position vs time
Shows radial offset, along-track velocity, and cross-track motion.

# Relative trajectory
The deputy spacecraft trajectory in the Hill frame.

# Control history for u_x, u_y, and u_z
For the LQR case, control input histories show how feedback accelerations change over time.

# Future Work

Planned extensions include:

- impulsive rendezvous maneuvers
- Hill frame visualization
- Kalman filter state estimations
- nonlinear relative motion models
- orbital transfer simulations
- Monte Carlo uncertainty simulations

# Author

Nicholas Tijerina  
MS Aerospace Engineering  
University of Houston

Research focus: aeroelasticity, controls, and aerospace dynamics.