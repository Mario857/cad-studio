"""plant-pot, textured outside (./cad detail plant-pot): basket weave, tree bark or chunky knit.

Only the outer walls of pot and saucer change. Inside, floor, drainage holes, rim and feet stay as model.py makes them; the
texture is at most 2.5 mm deep, less than the 4 mm of play between pot and saucer wall.
"""

META = dict(supports="off", unsupported="0.6 cm2 of 1 mm ledges under the weave strands, spread all around")
LOOKS = ["woven", "bark", "knit"]


def parts(m):
    offset = m.SAU_R_TOP + m.POT_R_TOP + m.GAP
    pot_wall = dict(d=2 * m.POT_R_BOT, grow=m.POT_R_TOP - m.POT_R_BOT, h=m.POT_H, sides=m.SIDES, z=(2, m.POT_H - 3.5),
                    thick=m.POT_WALL)
    saucer_wall = dict(d=2 * m.SAU_R_BOT, grow=m.SAU_R_TOP - m.SAU_R_BOT, h=m.SAU_H, sides=m.SIDES, z=(1.2, m.SAU_H - 1),
                       thick=m.SAU_WALL)
    return [dict(name="pot", solid=m.pot(), at=(-offset / 2, 0, 0), show=(0, 0, m.SAU_FLOOR + m.FOOT_H), wall=pot_wall),
            dict(name="saucer", solid=m.saucer(), at=(offset / 2, 0, 0), show=(0, 0, 0), wall=saucer_wall)]
