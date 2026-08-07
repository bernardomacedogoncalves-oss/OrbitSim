from orbitsim.body import CelestialBody


EARTH = CelestialBody(
    "Earth",
    5.972e24,
    6.371e6
)


MOON = CelestialBody(
    "Moon",
    7.342e22,
    1.737e6
)


MARS = CelestialBody(
    "Mars",
    6.417e23,
    3.389e6
)
SUN_MASS = 1.989e30


EARTH_ORBIT = 1.496e11  # metros

MARS_ORBIT = 2.279e11   # metros