"""Thin ring guides between ribs, with the hose at left."""
from build123d import Box, Compound, Pos, Rot, scale
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, mount
from cad.measure import line


if __name__ == "__main__":
    d = Dimensions()
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--second", action="store_true")
    if parser.parse_args().second:
        a, c = d.second_ring_x, d.collar_x-d.collar_thickness
        b, r = a+d.second_ring_thickness, d.second_ring_od/2
        next_r = d.collar_od/2
        label, gap_label = "Second thin ring", "Gap to collar"
    else:
        a, c = d.first_ring_x, d.second_ring_x
        b, r = a+d.first_ring_thickness, d.first_ring_od/2
        next_r = d.second_ring_od/2
        label, gap_label = "First thin ring", "Clear gap between thin rings"
    part = Rot(X=-90) * mount(d)
    first = part & (Pos((a+b)/2,0,0)*Box(b-a,100,100))
    rest = part - first
    diameter = Compound(children=[line(47,-r,47,r), line(a,r,49,r), line(a,-r,49,-r)])
    cut = (Rot(X=45)*part) & (Pos(a+4,0,r-1)*Box(18,0.5,10))
    detail = Pos(72-4*a,0,3-4*r)*scale(cut, by=4)
    x, y, z = 72, 72+4*(b-a), 72+4*(c-a)
    thickness = Compound(children=[line(x,3,x,24), line(y,3,y,24), line(x-2,21,y+2,21)])
    gap = Compound(children=[line(y,3,y,14), line(z,3+4*(next_r-r),z,14), line(y,12,z,12)])
    show(rest, first, detail, diameter, thickness, gap,
         names=["Hose at left", label, "Section x4", "Ring OD",
                "Ring thickness", gap_label],
         colors=["#8396a8","#008bd5","#8396a8","#008bd5","#fa7900","#bd31ae"],
         reset_camera=Camera.KEEP, render_edges=False, port=3941)
