"""Export the combined designs or compare them in OCP."""
import argparse
from build123d import Pos, Rot, export_step, export_stl, import_step
from cad.inlet import Dimensions, combined_mount, bag_end, drum, engrave


def check(part, d, down):
    assert part.is_valid and len(part.solids()) == 1
    for gauge in (drum(-1, 33.83, 58.09), drum(0, d.collar_x+d.neck_length, 56.69)):
        assert not (part & gauge)
    # Check both sides of each new 45 degree surface away from ribs.
    for x, radius in [(d.flange_x, d.flange_od/2),
                      (d.collar_x-d.collar_thickness, d.collar_od/2),
                      (d.collar_x+d.neck_length-1, d.neck_od/2+0.8)]:
        for delta in (-0.01, 0.01):
            p = (radius-0.4+delta)/2**0.5
            assert part.is_inside((x-0.4,p,p)) == (delta < 0)
    for y in (-10, 0, 10):
        assert not part.is_inside((d.flange_x-0.1, y, d.barrel_od/2+1))
    assert part.is_inside((35.35, 28.5, 0))
    assert part.is_inside((d.first_ring_x-1, 23, 23))
    assert part.is_inside((d.collar_x+d.neck_length+2, 9, 28.5)) == down


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--view", action="store_true")
    args = parser.parse_args()
    d = Dimensions()
    base = combined_mount(d)
    parts = []
    for down, name in [(False, "sideways"), (True, "downward")]:
        label = "FIT08D" if down else "FIT08S"
        upright = engrave(Rot(Y=-90)*base, d, label, d.collar_x-4)
        assert upright.volume < base.volume - 5
        part = Rot(Y=90)*upright + bag_end(d, down, bend_radius=7.0)
        check(part, d, down)
        parts.append(part)
        if not args.view:
            path = f"models/full-{name}"
            export_step(part, path+".step")
            restored = import_step(path+".step")
            check(restored, d, down)
            assert abs(restored.volume-part.volume) < 0.01
            assert export_stl(Rot(Y=-90)*part, path+".stl", tolerance=0.02, angular_tolerance=0.08)
            print(path, part.bounding_box())
    if args.view:
        from ocp_viewer import Camera, show
        show(Pos(0,48,0)*parts[0], Pos(0,-48,0)*parts[1],
             names=["FIT 08S sideways", "FIT 08D downward"], colors=["#899fae","#22adba"],
             reset_camera=Camera.RESET, port=3941, render_edges=True)
