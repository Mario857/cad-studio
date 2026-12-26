"""piggy-bank, sculpted (./cad detail piggy-bank): a rounded pig around the exact working parts of model.py.

Kept exactly: threaded belly boss, recess for the plug, coin slot, the plug itself. New: body, head, legs, ears, curly tail,
face, and an inside whose ceiling slopes at 45 deg, so it prints without supports. It holds a little less than the plain pig.
"""

LOOKS = ["round"]
COLOR = (0.80, 0.24, 0.27)
META = dict(supports="plate")  # from the bed only: supports inside could not be taken out. 2 mm ridge and thread print without
TURN = -50                  # degrees, for the picture


def parts(m):
    from build123d import Box, Cone, Cylinder, Pos

    from cadlib import ON_BED

    recess, nut = m.FLANGE_D / 2 + m.RECESS_CLEAR, m.THREAD_D / 2 + m.THREAD_CLEAR
    start = m.FLANGE_T + recess - nut
    height = start + m.THREAD_L + 2
    hole = Pos(0, 0, -1) * Cylinder(nut, height + 2, align=ON_BED)
    hole += Pos(0, 0, -1) * Cylinder(recess, m.FLANGE_T + 1, align=ON_BED)
    hole += Pos(0, 0, m.FLANGE_T) * Cone(recess, nut, recess - nut, align=ON_BED)
    boss = Cylinder(m.BOSS_D / 2, height, align=ON_BED) - hole + Pos(0, 0, start + m.THREAD_GAP) * m.thread(
        nut, m.THREAD_L - m.THREAD_GAP, outward=False)
    room = Pos(0, 0, -1) * Cylinder(m.BOSS_D / 2 - 1, height + 1, align=ON_BED)
    belly = Pos(m.PLUG_X, 0, 0)
    slot = Pos(m.SLOT_X, 0, 30) * Box(m.SLOT_L, m.SLOT_W, 90, align=ON_BED)
    return [dict(name="pig", solid=m.build_pig(), sculpt=dict(box=((-78, -52, 0), (84, 52, 102))),
                 cut=[belly * room, slot], add=[belly * boss], loops=1),          # loop = the curled tail
            dict(name="plug", solid=m.build_plug(), at=(0, 85, 0), show=None)]


def sculpt(k):
    from math import cos, pi, sin

    import numpy as np

    body = k.ellipsoid((-8, 0, 34), (62, 48, 48))
    body = k.blend(body, k.ellipsoid((40, 0, 42), (33, 34, 33)), 16)                              # head
    snout = np.maximum(k.limb((58, 0, 36), (82, 0, 37), 15, 12.5), k.x - 80)
    body = k.blend(body, snout, 9)
    body = k.blend(body, k.limb((52, 0, 14), (67, 0, 27.5), 16, 13), 12)                          # chin, carries the snout
    body = k.blend(body, k.ellipsoid((57, 23, 37), (10, 9, 9), pair=True), 8)                     # cheeks
    for x in (-40, 30):
        body = k.blend(body, k.limb((x, 31, 3), (x, 29, 26), 12.5, 13, pair=True), 7)             # legs
    trunk = body

    ex, ey, ez = k.x - 31, k.ay - 22, k.z - 77                                                    # ears lean out by 0.45 rad
    along, across = ez * cos(0.45) + ey * sin(0.45), ey * cos(0.45) - ez * sin(0.45)

    def leaf(at, wide, tall, thick, shift=0.0):
        w = wide * (1 - 0.3 * np.clip((along - at) / tall, -1, 1))                                # narrower towards the tip
        return (np.sqrt((ex / w) ** 2 + ((along - at) / tall) ** 2 + ((across - shift) / thick) ** 2) - 1) * thick

    ear = k.carve(leaf(8, 12.5, 17, 4.3), leaf(8.5, 7.6, 11, 2.6, -4.4), 1.2)
    body = k.blend(body, ear, 5)
    turns = [(i / 25, 2.5 * pi * i / 25) for i in range(26)]
    tail = [(-66 - 3.2 * f, 7.5 * sin(a) * (1 - f / 4), 50 + 7.5 * cos(a) * (1 - f / 4)) for f, a in turns]
    body = k.blend(body, k.tube(tail, 3.4, 3.2), 1.6)                                             # lies on the rump
    body = k.blend(body, k.ellipsoid((65.6, 14.5, 53.5), (4.6, 4.6, 5.4), pair=True), 0.8)        # eyes
    body = k.carve(body, k.ellipsoid((81, 5.2, 38), (5, 2.5, 3.7), pair=True), 1.0)               # nostrils
    body = k.stand(body, up_to=27)

    smile = np.abs(np.sqrt(k.y**2 + (k.z - 36.5) ** 2) - 19.5) - 1.0
    smile = np.maximum(np.maximum(smile, k.z - 31), np.maximum(50 - k.x, -(body + 1.3)))          # 1.3 mm deep
    body = k.carve(body, smile, 0.6)
    return k.hollow(body, wall=2.6, like=trunk)
