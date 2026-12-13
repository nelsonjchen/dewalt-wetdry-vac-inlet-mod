import argparse
from ocp_viewer import show
from cad.inlet import inlet, coupon, latch_coupon, Dimensions

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--downward", action="store_true")
    parser.add_argument("--coupon", action="store_true")
    parser.add_argument("--tapered", action="store_true")
    parser.add_argument("--inner", action="store_true")
    parser.add_argument("--fit04", action="store_true")
    parser.add_argument("--fit05", action="store_true")
    parser.add_argument("--fit06", action="store_true")
    parser.add_argument("--fit07", action="store_true")
    args = parser.parse_args()
    if args.fit05 or args.fit06 or args.fit07:
        from ocp_viewer import Camera
        from build123d import Rot
        rev = 7 if args.fit07 else 6 if args.fit06 else 5
        d = Dimensions() if rev == 7 else Dimensions(socket_depth=27.02)
        show(Rot(Z=180) * latch_coupon(d, revision=rev), names=[f"FIT {rev:02}"], colors=["#289aab"],
             port=3941, reset_camera=Camera.RESET, render_edges=True)
        raise SystemExit
    if args.coupon or args.tapered or args.inner or args.fit04:
        from ocp_viewer import Camera
        show(coupon(tapered=args.tapered, inner=args.inner, fit04=args.fit04), names=["FIT 04 side ribs" if args.fit04 else "FIT 03 tapered bore" if args.inner else "FIT 02 tapered" if args.tapered else "FIT 01"], colors=["#289aab"],
             port=3941, reset_camera=Camera.RESET, render_edges=True)
        raise SystemExit
    name = "Downward" if args.downward else "Stock sideways"
    show(inlet(downward=args.downward), names=[name + " (socket measured)"],
         colors=["#568ca3"], port=3941)
