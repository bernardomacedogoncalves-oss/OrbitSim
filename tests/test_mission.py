from orbitsim.mission import hohmann_transfer


def test_earth_mars_transfer():

    earth_orbit = 1.496e11

    mars_orbit = 2.279e11

    sun_mass = 1.989e30


    delta_v, time = hohmann_transfer(
        earth_orbit,
        mars_orbit,
        sun_mass
    )


    # Cerca de 2.9 km/s
    assert 2500 < delta_v < 3500


    # Cerca de 259 dias
    days = time / 86400

    assert 200 < days < 300