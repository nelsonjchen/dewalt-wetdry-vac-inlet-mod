"""Two local sections facing the same way for isometric comparison."""
from build123d import Box, Pos, Rot
from ocp_viewer import show, Camera
from cad.inlet import Dimensions, mount, drum

d = Dimensions()
part = mount(d)
end = d.collar_x-d.collar_thickness
r = d.barrel_od/2
pieces = []
for angle, length, width, shift in [(0,d.tab_length,d.tab_width,-10),
                                   (180,d.small_tab_length,d.small_tab_width,10)]:
    crop = (Rot(X=angle)*part) & (Pos(end-5,0,r+1)*Box(16,12,10))
    tab = crop & (Pos(end-length/2,0,r+2)*Box(length,width,4))
    if angle == 180:
        cap = (crop & (Pos(end+d.small_overlap/2,0,r+2)*Box(d.small_overlap,width,4)))
        tab += cap - drum(end-1,end+d.collar_thickness,d.collar_od)
    place = Pos(shift-end,0,-r)
    pieces.extend([place*(crop-tab), place*tab])
show(*pieces, names=["Latch side", "Long ramp", "Key side", "Short ramp"],
     colors=["#a1afba","#008bd5","#a1afba","#f58220"],
     reset_camera=Camera.RESET, render_edges=True, port=3941)
