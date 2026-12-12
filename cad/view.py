import argparse
from ocp_viewer import show
from cad.inlet import inlet, coupon

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--downward", action="store_true")
    parser.add_argument("--coupon", action="store_true")
    args = parser.parse_args()
    if args.coupon:
        from ocp_viewer import Camera
        show(coupon(), names=["Bucket fit coupon"], colors=["#289aab"],
             port=3941, reset_camera=Camera.RESET, render_edges=True)
        raise SystemExit
    name = "Downward" if args.downward else "Stock sideways"
    show(inlet(downward=args.downward), names=[name + " (socket measured)"],
         colors=["#568ca3"], port=3941)
