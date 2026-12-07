# project-pretty-derby

<div align="center">

# 🐎 Project Pretty Derby

### An Interactive Physics-Based Horse Motion Simulation

**Exploring Classical Mechanics Through Interactive Simulation**

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Pygame-2.x-green?logo=python&logoColor=white)](https://www.pygame.org/)
[![Status](https://img.shields.io/badge/Status-In%20Development-orange)]()
[![License](https://img.shields.io/badge/License-MIT-lightgrey)]()

</div>

---

## 📖 Overview

**Project Pretty Derby** is an interactive physics simulation developed using Python and Pygame. Inspired by the concept of humanoid horse characters, this project aims to visualize and explore the principles of classical mechanics through horizontal motion.

Rather than focusing purely on racing or gameplay mechanics, this project emphasizes the relationship between physical parameters and object motion.

The simulation explores how different physical conditions affect the movement of characters across various surfaces, such as grass, dirt, and mud.

The main objective is to transform abstract physics equations into an interactive and visually understandable simulation.

## 🎯 Project Objectives

- Visualize one-dimensional horizontal motion using Python.
- Implement Newton's laws of motion in a computational model.
- Investigate the effects of friction and air resistance.
- Compare the motion of different characters with different physical parameters.
- Explore how surface conditions influence acceleration and velocity.
- Provide an interactive environment for modifying simulation parameters.

## ⚙️ Physics Concepts

The simulation is designed around several fundamental concepts of classical mechanics.

### 1. Newton's Second Law

The motion of an object is governed by Newton's Second Law:

$$\displaystyle
\sum F = ma
\$$

Where:

- $$\(F\)$$ = Net force (N)
- $$\(m\)$$ = Mass (kg)
- $$\(a\)$$ = Acceleration (m/s²)

### 2. Horizontal Motion

The horizontal motion is modeled using:

$$\displaystyle
a_x = \frac{\sum F_x}{m}
\$$

Velocity and position are updated numerically over time.

$$\displaystyle
v_{t+\Delta t}=v_t+a_x\Delta t
\$$

$$\displaystyle
x_{t+\Delta t}=x_t+v_{t+\Delta t}\Delta t
\$$

### 3. Friction and Surface Interaction

Different surfaces can produce different frictional or traction conditions.

The friction force can be represented by:

$$\displaystyle
F_f=\mu N
\$$

Where:

- $$\(\mu\)$$ = Coefficient of friction
- $$\(N\)$$ = Normal force (N)

### 4. Air Resistance

Air resistance can be incorporated into the motion model.

For a quadratic drag model:

$$\displaystyle
F_d=\frac{1}{2}\rho C_d A v^2
\$$

Where:

- $$\(\rho\)$$ = Air density (kg/m³)
- $$\(C_d\)$$ = Drag coefficient
- $$\(A\)$$ = Reference area (m²)
- $$\(v\)$$ = Relative velocity (m/s)

*Note: The equations above describe the intended physical framework. The actual implementation may evolve during development.*

## 🐴 Simulation Features

| Feature | Description |
|---|---|
| Character Simulation | Multiple humanoid horse characters |
| Horizontal Motion | Numerical simulation of displacement and velocity |
| Surface Interaction | Different surface conditions |
| Friction Model | Investigating surface-dependent friction |
| Air Resistance | Studying aerodynamic drag |
| Parameter Settings | Interactive modification of simulation parameters |
| Background Environment | Visual representation of different environments |

Features are being developed incrementally.

## 🛠️ Technologies

- **Python** — Main programming language.
- **Pygame** — 2D rendering and simulation environment.
- **NumPy** — Numerical computation (where required).
- **CSV** — Data storage and experiment results.

## 📂 Project Structure

```text
project-pretty-derby/
│
├── assets/
│   └── horse-sheets/
│       └── Character spritesheets
│
├── data/
│   └── Simulation data and configurations
│
├── ui/
│   └── settings_menu.py
│
├── base-coding.py
├── chara.py
├── physics.py
├── settings.py
│
├── README.md
└── requirements.txt
```

*The directory structure may change as the project develops.*

## 🚀 Getting Started

### Prerequisites

Make sure Python is installed on your computer.

Recommended Python version: 3.10 or newer.

### 1. Clone the Repository

```bash
git clone https://github.com/weedapu/project-pretty-derby.git
```

### 2. Navigate to the Project Directory

```bash
cd project-pretty-derby
```

### 3. Install Dependencies

```bash
pip install pygame numpy
```

### 4. Run the Simulation

```bash
python base-coding.py
```

If the main entry point changes during development, use the corresponding main Python file.

## 🔬 Research & Development

This project is also intended as a small computational physics study.

Some potential investigations include:

- How does the coefficient of friction affect acceleration?
- How does air resistance influence maximum velocity?
- How do different physical parameters affect character movement?
- How does numerical time-step size influence simulation accuracy?
- How do different surfaces affect the resulting displacement over time?

These investigations can be expanded through numerical analysis, data visualization, and comparisons with analytical solutions.

## 🗺️ Development Roadmap

- [x] Initial Pygame environment
- [x] Basic horizontal motion model
- [x] Character sprite integration
- [ ] Multiple character configurations
- [ ] Interactive settings menu
- [ ] Different surface conditions
- [ ] Friction and traction model
- [ ] Air resistance model
- [ ] Run Style and movement behavior
- [ ] Real-time physics data visualization
- [ ] Simulation data export and analysis
- [ ] Model validation and numerical accuracy evaluation

## 🤝 Contributing

Suggestions, ideas, and improvements are welcome!

If you are interested in computational physics, Python, or interactive simulations, feel free to explore this repository.

## 📌 Project Status

**Project Pretty Derby is currently under active development.**

The simulation model, interface, and physical parameters are subject to change as new features and improvements are introduced.

---

<div align="center">

### Made with Python, Pygame, and Physics.

*Turning Physics into Interactive Experiences.*

</div>
