"""Final collar and optional overall length check. Hose at left."""
from build123d import Box, Compound, Pos, Rot
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, mount, drum
from cad.measure import line


if __name__ == "__main__":
    d = Dimensions()
    b = d.collar_x
    a = b-d.collar_thickness
    r = d.collar_od/2
    part = Rot(X=-90) * mount(d)
    collar = part & (Pos((a+b)/2,0,0)*Box(b-a,100,100))
    neck = drum(b,b+10,d.neck_od) - drum(b-1,b+11,d.bore)
    diameter = Compound(children=[line(b+15,-r,b+15,r), line(b,r,b+17,r),
                                  line(b,-r,b+17,-r)])
    thickness = Compound(children=[line(a,r,a,47), line(b,r,b,47), line(a-5,44,b+5,44)])
    span = Compound(children=[line(0,-d.lip_od/2,0,-47), line(b,-r,b,-47),
                              line(0,-44,b,-44)])
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    if parser.parse_args().check:
        f = d.flange_x
        flange = part & (Pos(f+d.flange_thickness/2,0,0)*Box(d.flange_thickness,100,100))
        check = Compound(children=[line(f,d.flange_od/2,f,47), line(b,r,b,47),
                                   line(f,44,b,44)])
        show(part-collar-flange, flange, collar, neck, check,
             names=["Body", "Large flange", "Final collar", "Bag neck stub", "Outside span"],
             colors=["#8396a8","#009bcc","#ff8b16","#8396a8","#c044bd"],
             reset_camera=Camera.KEEP, render_edges=False, port=3941)
        raise SystemExit
    show(part-collar, collar, neck, diameter, thickness, span,
         names=["Hose at left", "Final collar", "Bag neck stub", "Collar OD",
                "Collar thickness", "Front face to back of collar"],
         colors=["#8396a8","#008bd5","#8396a8","#008bd5","#fa7900","#bd31ae"],
         reset_camera=Camera.KEEP, render_edges=False, port=3941)
