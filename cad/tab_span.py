"""Side profile of both locking tabs with outside caliper contacts."""
from build123d import Box, Compound, Pos
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, mount
from cad.measure import line

d = Dimensions()
end = d.collar_x-d.collar_thickness
r = d.barrel_od/2
part = mount(d) & (Pos(end-5,0,0)*Box(19,90,90))
tabs, guides = [], []
for sign, length, width in [(1,d.tab_length,d.tab_width),
                             (-1,d.small_tab_length,d.small_tab_width)]:
    tabs.append(part & (Pos(end-length/2,0,sign*(r+2))*Box(length,width,4)))
    guides.append(line(end-length+0.21,sign*d.peak_radius(sign),end+15,sign*d.peak_radius(sign)))
guides.append(line(end+13,-d.peak_radius(-1),end+13,d.peak_radius(1)))
show(part-tabs[0]-tabs[1], *tabs, Compound(children=guides),
     names=["Ring and collar", "Latch side", "Small tab", "Peak to peak"],
     colors=["#9baab7","#008bd5","#fa7900","#bd31ae"],
     reset_camera=Camera.KEEP, render_edges=False, port=3941)
