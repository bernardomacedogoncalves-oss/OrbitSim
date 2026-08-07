from orbitsim.body import CelestialBody
from orbitsim.physics import orbital_velocity
from orbitsim.integrator import velocity_verlet
from orbitsim.visualization import plot_orbit


def main():

    earth = CelestialBody(
        "Earth",
        5.972e24,
        6.371e6
    )

    # Altitude aproximada da ISS
    altitude = 400000

    # Distância ao centro da Terra
    orbit_radius = earth.radius + altitude


    # Velocidade orbital necessária
    velocity = orbital_velocity(
        earth.mass,
        orbit_radius
    )


    iss = CelestialBody(
        "ISS",
        420000,
        0,
        position=(orbit_radius, 0),
        velocity=(0, velocity)
    )


    x_positions = []
    y_positions = []


    print("Posição inicial:")
    print(iss.position)


    # Simulação de 1 órbita aproximada
    simulation_time = 5400  # segundos (~90 minutos)

    for i in range(simulation_time):

        velocity_verlet(
            iss,
            earth,
            1
        )

        x_positions.append(
            iss.position[0]
        )

        y_positions.append(
            iss.position[1]
        )


    print("\nDepois da simulação:")
    print(iss.position)

    print("\nVelocidade final:")
    print(iss.velocity)


    # Mostrar órbita
    plot_orbit(
        x_positions,
        y_positions,
        earth.radius
    )


if __name__ == "__main__":
    main()

