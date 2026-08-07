# OrbitSim
Python-based orbital mechanics simulator
# 🚀 OrbitSim

![Python](https://img.shields.io/badge/Python-3.11-blue)
![PySide6](https://img.shields.io/badge/GUI-PySide6-green)
![Tests](https://img.shields.io/badge/tests-passing-success)
![License](https://img.shields.io/badge/license-MIT-orange)

## Orbital Mechanics & Mission Design Simulator

OrbitSim is a Python-based orbital mechanics simulator developed to study spacecraft trajectories, orbital dynamics and space mission planning.

The project implements classical orbital mechanics concepts, numerical integration methods and a graphical interface for mission analysis.

---

# 🌌 Features

## 🛰️ Orbital Mechanics

- Newtonian gravitational model
- Circular orbital velocity calculation
- Orbital period calculation
- Spacecraft trajectory propagation
- Velocity Verlet numerical integration

---

## 🚀 Mission Design

OrbitSim includes mission analysis tools:

- Hohmann transfer calculations
- Delta-v estimation
- Interplanetary transfer time
- Earth → Mars mission analysis
- Planet selection system

Example:

```
Earth → Mars

Delta-v:
~2.94 km/s

Travel time:
~259 days
```

---

# 🌍 Supported Bodies

Current database:

| Body | Included |
|---|---|
| Earth | ✅ |
| Moon | ✅ |
| Mars | ✅ |
| Sun | ✅ |

---

# 🖥️ Graphical Interface

OrbitSim includes a PySide6 interface with:

- Mission Planner
- Planet selection
- Automatic calculations
- Mission reports
- Orbit visualization

Example workflow:

```
Select origin planet
        ↓
Select destination
        ↓
Calculate mission
        ↓
View Delta-v and transfer time
```

---

# 📊 Visualization

The simulator can display:

- Satellite trajectories
- Planetary orbits
- Hohmann transfer paths

Visual outputs are generated using Matplotlib.

---

# 🧮 Physics Model

The simulator uses Newton's law of universal gravitation:

\[
F = G \frac{m_1 m_2}{r^2}
\]


Orbital velocity:

\[
v = \sqrt{\frac{GM}{r}}
\]


Orbital period:

\[
T = 2\pi\sqrt{\frac{r^3}{GM}}
\]


Numerical propagation is performed using the Velocity Verlet integration method.

---

# 📂 Project Structure

```
OrbitSim/

├── src/
│   └── orbitsim/
│       │
│       ├── body.py
│       ├── physics.py
│       ├── integrator.py
│       ├── mission.py
│       ├── planets.py
│       ├── solar_system.py
│       ├── visualization.py
│       └── gui.py
│
├── tests/
│   ├── test_physics.py
│   └── test_mission.py
│
├── README.md
├── requirements.txt
├── pytest.ini
└── LICENSE
```

---

# 🛠️ Technologies

Built with:

- Python
- NumPy
- Matplotlib
- PySide6
- Pytest

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/OrbitSim.git
```

Enter the project folder:

```bash
cd OrbitSim
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Simulator

Launch the graphical interface:

```bash
python src/orbitsim/gui.py
```

---

# 🧪 Running Tests

Run:

```bash
pytest
```

Expected result:

```
tests passed
```

---

# 🛰️ Development Roadmap

## Completed

- [x] Orbital physics engine
- [x] Gravity simulation
- [x] Velocity Verlet integrator
- [x] Orbital visualization
- [x] Mission Planner
- [x] Hohmann transfers
- [x] Automated testing
- [x] Graphical interface


## Future Improvements

- [ ] N-body simulation
- [ ] Real planetary ephemeris data
- [ ] 3D visualization
- [ ] Atmospheric drag model
- [ ] Rocket propulsion model
- [ ] Launch window calculation

---

# 👨‍💻 Author

Bernardo

Aerospace Engineering Student

---

# 📜 License

This project is licensed under the MIT License.
