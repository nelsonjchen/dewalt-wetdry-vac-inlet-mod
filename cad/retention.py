"""Side view and enlarged section between ribs. Hose end on the left."""
from build123d import Box, Compound, Pos, Rot, scale
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, mount
from cad.measure import line


if __name__ == "__main__":
    d = Dimensions()
    f = d.flange_x
    back = f + d.flange_thickness
    ring = d.first_ring_x
    r = d.flange_od/2
    part = Rot(X=-90) * mount(d)
    diameter = Compound(children=[
        line(-9,-r,-9,r), line(-11,r,f,r), line(-11,-r,f,-r)])
    # Slice through a clear sector, away from the longitudinal ribs.
    cut = (Rot(X=45) * part) & (Pos(f+3,0,r-3)*Box(16,0.5,12))
    detail = Pos(68-4*f,0,6-4*r) * scale(cut, by=4)
    a, b, c = 68, 68+4*(back-f), 68+4*(ring-f)
    thickness = Compound(children=[line(a,6,a,21), line(b,6,b,21),
                                   line(a-2,18,b+2,18)])
    gap = Compound(children=[line(b,5,b,12), line(c,6+4*(d.first_ring_od/2-r),c,12),
                             line(b,10,c,10)])
    show(part, detail, diameter, thickness, gap,
         names=["Hose at left", "Section x4", "Flange diameter",
                "Flange thickness", "Clear gap to first ring"],
         colors=["#8396a8","#8396a8","#008bd5","#fa7900","#bd31ae"],
         reset_camera=Camera.KEEP, render_edges=False, port=3941)
