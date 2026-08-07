import math

from orbitsim.physics import orbital_velocity, orbital_period


def test_iss_orbital_velocity():

    earth_mass = 5.972e24

    altitude = 400000

    earth_radius = 6.371e6

    radius = earth_radius + altitude


    velocity = orbital_velocity(
        earth_mass,
        radius
    )


    # ISS ~7.67 km/s
    assert 7500 < velocity < 7800



def test_iss_orbital_period():

    earth_mass = 5.972e24

    altitude = 400000

    earth_radius = 6.371e6

    radius = earth_radius + altitude


    period = orbital_period(
        radius,
        earth_mass
    )


    # Aproximadamente 92 minutos
    minutes = period / 60


    assert 85 < minutes < 100