import matplotlib.pyplot as plt
import numpy as np


def plot_transfer(
        r1,
        r2
):

    theta = np.linspace(
        0,
        2*np.pi,
        500
    )


    earth_x = r1 * np.cos(theta)
    earth_y = r1 * np.sin(theta)


    mars_x = r2 * np.cos(theta)
    mars_y = r2 * np.sin(theta)


    # Órbitas

    plt.plot(
        earth_x,
        earth_y,
        label="Earth orbit"
    )

    plt.plot(
        mars_x,
        mars_y,
        label="Mars orbit"
    )


    # Sol

    plt.scatter(
        0,
        0,
        s=200,
        label="Sun"
    )


    # Transferência

    transfer_radius = (
        r1+r2
    )/2


    transfer_x = (
        transfer_radius *
        np.cos(theta)
    )

    transfer_y = (
        transfer_radius *
        np.sin(theta)
    )


    plt.plot(
        transfer_x,
        transfer_y,
        linestyle="--",
        label="Hohmann transfer"
    )


    plt.axis(
        "equal"
    )

    plt.legend()

    plt.title(
        "OrbitSim - Hohmann Transfer"
    )

    plt.show()