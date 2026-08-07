import math

G = 6.67430e-11  # constante gravitacional universal


def gravitational_force(m1, m2, distance):
    """
    Calcula a força gravitacional entre dois corpos.
    """
    return G * (m1 * m2) / (distance ** 2)


def orbital_velocity(mass, radius):
    """
    Calcula a velocidade necessária para uma órbita circular.
    """
    return math.sqrt(G * mass / radius)
def gravitational_acceleration(mass, distance):
    """
    Calcula a aceleração gravitacional criada por um corpo.
    """
    return G * mass / (distance ** 2)

def orbital_period(radius, mass):
    """
    Calcula o período orbital.
    """

    return 2 * math.pi * math.sqrt(
        radius**3 / (G * mass)
    )