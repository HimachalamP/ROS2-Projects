from math import pi

def square(seconds, speed, side):
    if side <= 0 or speed < 0:
        raise ValueError('Require positive side and nonnegative speed')
    leg, d = divmod((seconds * speed) % (4 * side), side)
    return ((d, 0., 0.), (side, d, pi/2),
            (side-d, side, pi), (0., side-d, -pi/2))[int(leg)]
