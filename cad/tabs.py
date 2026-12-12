"""Enlarged top view, hose left. Tab profile remains provisional."""
from build123d import Box, Compound, Pos, Rot
from ocp_viewer import Camera, show
from cad.inlet import Dimensions, mount
from cad.measure import line


if __name__ == "__main__":
    d = Dimensions()
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--small", action="store_true")
    small = parser.parse_args().small
    tab_width = d.small_tab_width if small else d.tab_width
    end = d.collar_x-d.collar_thickness
    start = end-(d.small_tab_length if small else d.tab_length)
    r = d.barrel_od/2
    crop = (Rot(X=180 if small else 0) * mount(d)) & (Pos(end-10,0,r+2)*Box(30,16,13))
    tab = crop & (Pos((start+end)/2,0,r+2)*Box(end-start,tab_width,4))
    rotate = Rot(X=90)
    def guide(*segments):
        return Pos(0,-r-9,0)*Compound(children=[line(*s) for s in segments])

    def width(x, offset, size):
        h = size/2
        return guide((offset,-h,offset,h), (x,h,offset,h), (x,-h,offset,-h))

    if small:
        left = d.flange_x+d.flange_thickness
        right = left+d.block_length
        top = r+d.block_height
        block = crop & (Pos((left+right)/2,0,(top+r)/2)*Box(d.block_length,d.block_width,top-r+0.01))
        show(rotate*(crop-block-tab), rotate*block, rotate*tab,
             width(left+1,left-4,d.block_width),
             guide((left,d.block_width/2,left,9),(right,d.block_width/2,right,9),(left,8,right,8)),
             names=["Mount", "Possible key", "Small tab", "Block width", "Block length"],
             colors=["#a1acb8","#009bd5","#ff931b","#0070b0","#bd31ae"],
             reset_camera=Camera.KEEP, render_edges=True, port=3941)
        raise SystemExit
    a = tab_width/2
    show(rotate*(crop-tab), rotate*tab,
         width(start+1,end+5,tab_width),
         guide((start,a,start,11),(end,a,end,11),(start,10,end,10)),
         names=["Mount detail", "Latch-side tab", "Tab width", "Tab length to collar"],
         colors=["#a1acb8","#009bd5","#0070b0","#bd31ae"],
         reset_camera=Camera.KEEP, render_edges=True, port=3941)
