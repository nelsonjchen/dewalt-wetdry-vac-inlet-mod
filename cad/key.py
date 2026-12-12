"""Outside caliper span at the first ring. Key at bottom, hose left."""
from build123d import Box, Compound, Pos
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, mount
from cad.measure import line

d = Dimensions()
part = mount(d)
a = d.first_ring_x
b = a+d.first_ring_thickness
x = (a+b)/2
r = d.first_ring_od/2
h = d.barrel_od/2+d.block_height
left = d.flange_x+d.flange_thickness
key = part & (Pos(left+d.block_length/2,0,-h+d.block_height/2)*Box(d.block_length,d.block_width,d.block_height))
ring = part & (Pos(x,0,r/2)*Box(b-a,100,r+0.01))
span = Compound(children=[line(x,r,55,r), line(x,-h,55,-h), line(53,-h,53,r)])
show(part-key-ring, key, ring, span,
     names=["Mount", "Possible key", "First ring opposite key", "Outside span"],
     colors=["#98a8b6","#008bd5","#fa7900","#bd31ae"],
     reset_camera=Camera.RESET, render_edges=False, port=3941)
