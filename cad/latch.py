"""Front and center section of the latch, projected from -Y in OCP."""
from build123d import Box, Compound, Pos, Rot
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, mount
from cad.measure import line


def marks(lines):
    return Pos(0, -2, 0) * Compound(children=[line(*p) for p in lines])


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--outside", action="store_true")
    args = parser.parse_args()
    d = Dimensions()
    part = mount(d)
    half = d.loop_width/2
    under = d.barrel_od/2+d.loop_height
    top = under+d.bridge_thickness
    front = Rot(Z=90) * (part & (Pos(1,0,36)*Box(2,34,22)))
    section = Pos(27,0,0) * (part & (Pos(7,0,36)*Box(14,1,22)))
    width = marks([(-half,36,half,36)] +
                  [(x,34.8,x,37.2) for x in (-half,half)])
    thickness = marks([(11,z,21,z) for z in (under,top)] +
                      [(19,under-1,19,top+1)])
    end = 27+d.latch_recess
    recess = marks([(27,27,end,27), (27,26,27,top), (end,26,end,d.barrel_od/2)])
    labels = ["Slot width", "Bridge thickness", "Rim setback"]
    if args.outside:
        # Include the curved barrel edge behind the cutout in the front view.
        extent = d.latch_recess+1
        front = Rot(Z=90) * (part & (Pos(extent/2,0,36)*Box(extent,34,22)))
        radius = d.barrel_od/2
        half = d.loop_outer/2
        width = marks([(0,radius,0,under)] +
                      [(-1.6,z,1.6,z) for z in (radius,under)])
        thickness = marks([(-half,top+4,half,top+4)] +
                          [(x,top-2,x,top+5) for x in (-half,half)])
        end = 27+d.bridge_depth
        recess = marks([(27,top+4,end,top+4)] +
                       [(x,top,x,top+5) for x in (27,end)])
        labels = ["Clear height at center", "Outside width", "Bridge depth"]
    show(front, section, width, thickness, recess,
         names=["Front", "Center cut", *labels],
         colors=["#8795a5","#8795a5","#008bd5","#fa7900","#bd31ae"],
         reset_camera=Camera.KEEP, render_edges=False, port=3941)
