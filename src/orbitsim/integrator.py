from orbitsim.physics import G


def velocity_verlet(body, central_body, dt):

    x, y = body.position
    vx, vy = body.velocity

    r = (x**2 + y**2)**0.5


    ax = -G * central_body.mass * x / r**3
    ay = -G * central_body.mass * y / r**3


    x += vx * dt + 0.5 * ax * dt**2
    y += vy * dt + 0.5 * ay * dt**2


    new_r = (x**2 + y**2)**0.5


    new_ax = -G * central_body.mass * x / new_r**3
    new_ay = -G * central_body.mass * y / new_r**3


    vx += 0.5 * (ax + new_ax) * dt
    vy += 0.5 * (ay + new_ay) * dt


    body.position = (x, y)
    body.velocity = (vx, vy)