# Clohessy–Wiltshire Relative Motion Simulator

This project implements a Python simulation of spacecraft relative motion using the Clohessy–Wiltshire (Hill) equations. The model describes the motion of a deputy spacecraft relative to a chief spacecraft in circular orbit.

The simulator integrates the linearized orbital dynamics using a custom Runge–Kutta 4th order (RK4) integrator and generates plots showing the resulting trajectories.

This project was developed as part of a guidance, navigation, and control (GNC) learning series focused on orbital mechanics and spacecraft dynamics.

---

# Physics Model

The Clohessy–Wiltshire equations describe relative motion in the Hill reference frame:

x'' − 2n y' − 3n² x = 0  
y'' + 2n x' = 0  
z'' + n² z = 0

where:

x : radial direction  
y : along-track direction  
z : cross-track direction  
n : mean motion of the chief spacecraft

Mean motion is computed from orbital altitude using

n = sqrt( μ / r³ )

where μ is Earth's gravitational parameter.

---

# Numerical Integration

The system is integrated using a custom RK4 integrator implemented in:
src/rk4.py


The solver propagates the state vector
[x, y, z, ẋ, ẏ, ż]


with a fixed timestep.

---

# Project Structure
space-gnc
│
├── src
│ ├── cw.py # Clohessy–Wiltshire dynamics
│ ├── rk4.py # RK4 integrator
│ └── run_cw_demo.py # Simulation script
│
├── results
│ └── plots # Generated plots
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

Run the CW demo:
python -m src.run_cw_demo


The script simulates a deputy spacecraft initially offset 100 m in the radial direction from the chief spacecraft in a 400 km circular orbit.

Generated plots are saved to:
results/plots/


---

# Example Outputs

The simulation generates:

### Relative position vs time
Shows radial, along-track, and cross-track motion.

### Relative trajectory
The deputy spacecraft trajectory in the Hill frame.

---

# Future Work

Planned extensions include:

- impulsive rendezvous maneuvers
- Hill frame visualization
- LQR formation control
- nonlinear relative motion models
- orbital transfer simulations

---

# Author

Nicholas Tijerina  
MS Aerospace Engineering  
University of Houston

Research focus: aeroelasticity, controls, and aerospace dynamics.