import matplotlib.pyplot as plt


def plot_orbit(x_positions, y_positions, earth_radius):

    fig, ax = plt.subplots()

    # Desenhar a Terra
    earth = plt.Circle(
        (0, 0),
        earth_radius,
        fill=False
    )

    ax.add_patch(earth)

    # Desenhar trajetória
    ax.plot(
        x_positions,
        y_positions
    )

    ax.set_aspect("equal")

    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")

    ax.set_title("OrbitSim - ISS Orbit")

    plt.show()