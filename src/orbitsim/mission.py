import math

from orbitsim.physics import G
from orbitsim.planets import SUN_MASS


def hohmann_transfer(
        r1,
        r2,
        central_mass
):

    v_initial = math.sqrt(
        G * central_mass / r1
    )


    transfer_velocity = math.sqrt(
        G * central_mass *
        (
            (2 / r1) -
            (1 / ((r1 + r2) / 2))
        )
    )


    delta_v = abs(
        transfer_velocity - v_initial
    )


    transfer_time = math.pi * math.sqrt(
        ((r1 + r2) / 2) ** 3 /
        (G * central_mass)
    )


    return delta_v, transfer_time



def earth_to_mars():

    return hohmann_transfer(
        1.496e11,
        2.279e11,
        SUN_MASS
    )