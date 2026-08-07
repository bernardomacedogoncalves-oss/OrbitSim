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