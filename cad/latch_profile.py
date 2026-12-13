"""FIT 07 center section with caliper references for the stock latch."""
from build123d import Box, Compound, Pos, Rot
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, latch_coupon
from cad.measure import line


def guides(*segments):
    return Compound(children=[line(*segment) for segment in segments])


if __name__ == "__main__":
    part = Rot(Y=90) * latch_coupon(Dimensions())
    section = part & (Pos(6,1,39) * Box(14,2,13))
    assert section.is_valid and len(section.solids()) == 1
    # Read the actual corners of the cut face, including the rim height.
    points = [v for v in section.vertices() if abs(v.Y) < 1e-5]
    rim = max(v.Z for v in points)
    rear = sorted((v for v in points if v.X > 5), key=lambda v: v.Z)
    low, high = rear[0], rear[-1]
    assert high.Z > low.Z and high.X < low.X
    # Dimension to the theoretical corner above the crown round.
    crown_x = Dimensions().crown_depth
    a, b = high.Z+4, low.Z-2.5
    orange = guides((0,a,crown_x,a), (0,rim,0,a+.6),
                    (crown_x,high.Z,crown_x,a+.6))
    blue = guides((0,b,low.X,b), (0,b-.6,0,low.Z+1),
                  (low.X,b-.6,low.X,low.Z))
    purple = guides((3,high.Z,10,high.Z), (2,rim,10,rim),
                    (9,high.Z-.5,9,rim+.5))
    view = Rot(Z=45) * Rot(X=-27) * Pos(-4,0,-40)
    show(*(view * shape for shape in (section,orange,blue,purple)),
         names=["FIT 07 bridge section", "Top depth", "Catch depth", "Rim above bridge"],
         colors=["#8098a5","#ff7800","#008bff","#ae31ce"],
         reset_camera=Camera.RESET, render_edges=False, port=3941)
