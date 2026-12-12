"""Viewer-only measurement guides. Look from -Y with latch on the far side."""
from build123d import Box, Compound, Pos, Rot
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, inlet


def line(x1, z1, x2, z2):
    return Pos((x1+x2)/2, 0, (z1+z2)/2) * Box(
        abs(x2-x1) or 0.42, 0.42, abs(z2-z1) or 0.42)


def guides(d):
    r, t, f = d.barrel_od/2, d.lip_thickness, d.flange_x
    lip = d.lip_od/2
    flange = d.flange_od/2
    x = (t+f)/2
    return [
        [line(-15,-r,-15,r), line(-18,r,x,r), line(-18,-r,x,-r)],
        [line(0,lip,0,47), line(t,lip,t,47), line(-5,44,t+5,44)],
        [line(0,-lip,0,-50), line(f,-flange,f,-50), line(0,-47,f,-47)],
    ]


if __name__ == "__main__":
    d = Dimensions()
    part = Rot(X=-90) * inlet(d)
    cuts = [-1, d.lip_thickness, d.flange_x, d.flange_x+d.flange_thickness, part.bounding_box().max.X+1]
    sections = [part & (Pos((a+b)/2, 0, 0) * Box(b-a, 110, 110))
                for a, b in zip(cuts, cuts[1:])]
    assert abs(sum(s.volume for s in sections)-part.volume) < 0.01
    groups = [Compound(children=[sections[i], *lines])
              for i, lines in zip((1, 0, 2), guides(d))]
    show(*groups, sections[-1], names=["1 Barrel OD", "2 Lip thickness",
         "3 Front to flange", "Rest of inlet"],
         colors=["#009bcc", "#ff8b16", "#c044bd", "#a5afb9"],
         reset_camera=Camera.KEEP,
         render_edges=False, port=3941)
