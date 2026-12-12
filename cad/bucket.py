"""Illustrative caliper guide only. No bucket dimensions inferred for fit."""
from build123d import Box, Compound, Cylinder, Pos, scale
from ocp_viewer import Camera, show
from cad.measure import line


def marks(*segments):
    return Pos(0,-8,0)*Compound(children=[line(*s) for s in segments])


# Front elevation, with keyway at six o'clock as in 14826.
rim = Cylinder(40, 3, rotation=(90,0,0)) - Cylinder(34, 6, rotation=(90,0,0))
rim -= Pos(0,0,-35)*Box(5,6,4)
diameter = marks((-34,0,34,0), (-34,-3,-34,3), (34,-3,34,3))

# Enlarged detail of the same notch. Center-depth datum is the uncut circle.
detail = rim & (Pos(0,0,-35)*Box(16,6,12))
detail = Pos(86,0,116)*scale(detail, by=4)
width = marks((76,-10,96,-10), (76,-24,76,-7), (96,-24,96,-7))
depth = marks((86,-20,109,-20), (86,-32,109,-32), (106,-20,106,-32))

# Axial section of the lower edge. Outside left, inside right.
# A schematic raised sleeve meets the vertical bucket wall.
section = Pos(99,0,21)*Box(6,3,26) + Pos(81,0,31)*Box(32,3,6)
wall = marks((96,5,102,5), (96,3,96,12), (102,3,102,12))
reach = marks((65,41,102,41), (65,32,65,44), (102,32,102,44))
assert all(piece.is_valid for piece in (rim, detail, section))
show(rim, section, detail, diameter, wall, reach, width, depth,
     names=["Outside view", "Side cut", "Notch enlarged", "Opening ID",
            "Wall thickness", "Lip to inner wall", "Notch width", "Notch depth"],
     colors=["#edb636"]*3+["#007cc8","#f65b00","#d52548","#008758","#9822cb"],
     port=3941, reset_camera=Camera.KEEP, render_edges=False)
