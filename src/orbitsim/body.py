class CelestialBody:
    """
    Representa um corpo celeste no simulador orbital.
    """

    def __init__(self, name, mass, radius, position=(0, 0), velocity=(0, 0)):
        self.name = name
        self.mass = mass
        self.radius = radius
        self.position = position
        self.velocity = velocity

    def __str__(self):
        return (
            f"{self.name}\n"
            f"Massa: {self.mass} kg\n"
            f"Raio: {self.radius} m\n"
            f"Posição: {self.position} m\n"
            f"Velocidade: {self.velocity} m/s"
        )