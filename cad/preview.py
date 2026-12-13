"""Orthographic README views from the final print meshes, with a depth buffer."""
import numpy as np
from PIL import Image


def render(name, direction, color):
    # Binary STL is stored mouth down. Return to the installed orientation.
    mesh = np.fromfile(f"models/full-{name}.stl", offset=84,
                       dtype=[("normal","<3f4"), ("points","<9f4"), ("attr","<u2")])
    points = mesh["points"].reshape(-1,3,3) @ np.array([[0,0,-1],[0,1,0],[1,0,0]])
    view = np.array(direction) / np.linalg.norm(direction)
    right = np.cross([0,0,1], view)
    right /= np.linalg.norm(right)
    xyz = points @ np.stack([right, np.cross(right,view), view], axis=1)
    a,b,c = xyz.transpose(1,0,2)
    normal = np.cross(b-a,c-a)
    visible = normal[:,2] < -1e-9
    xyz = xyz[visible]
    width, height = 1800, 1440
    xyz[:,:,:2] -= (xyz[:,:,:2].min((0,1))+xyz[:,:,:2].max((0,1)))/2
    xyz *= 0.93 * min(width,height*1.25) / max(np.ptp(xyz[:,:,0]),1.25*np.ptp(xyz[:,:,1]))
    xyz[:,:,:2] += (width/2,height/2)
    depth = np.full(width*height,-np.inf)
    # Batch bounding boxes of similar sizes to keep temporary arrays small.
    lo = np.ceil(xyz[:,:,:2].min(1)).astype(int)
    sizes = np.floor(xyz[:,:,:2].max(1)).astype(int)-lo+1
    count = sizes.prod(1)
    order = np.argsort(count)[::-1][:np.count_nonzero(count)]
    pos = 0
    while pos < len(order) and count[order[pos]]:
        n = count[order[pos]]
        ids = order[pos:pos+max(1,250000//n)]
        pos += len(ids)
        k = np.arange(n)
        x = lo[ids,0,None]+k%sizes[ids,0,None]
        y = lo[ids,1,None]+k//sizes[ids,0,None]
        a,b,c = xyz[ids].transpose(1,2,0)[:,:,:,None]
        u,v = b-a,c-a
        det = u[0]*v[1]-v[0]*u[1]
        s = ((x-a[0])*v[1]-(y-a[1])*v[0])/det
        t = ((y-a[1])*u[0]-(x-a[0])*u[1])/det
        hit = (s>=0)&(t>=0)&(s+t<=1)&(k<count[ids,None])
        z = a[2]+s*u[2]+t*v[2]
        np.maximum.at(depth,(y*width+x)[hit],z[hit])
    depth = depth.reshape(height,width)
    mask = np.isfinite(depth)
    depth[~mask] = -5000
    dy,dx = np.gradient(depth)
    light = (0.7+0.45*dx+0.65*dy)/np.sqrt(1+dx*dx+dy*dy)
    shade = .46+.63*np.maximum(0,light)
    shade[np.hypot(dx,dy)>6] = .32
    rgb = shade[:,:,None]*np.array(color)
    rgb[~mask] = [247,249,251]
    return Image.fromarray(np.clip(rgb,0,255).astype('uint8')).resize((720,576),Image.Resampling.LANCZOS)


if __name__ == "__main__":
    teal = [40,166,180]
    render("downward", (-1,-1.6,.85), teal).save("docs/socket.png")
    for name, color in [("sideways",[125,152,181]),("downward",teal)]:
        render(name, (1,1.4,-.85), color).save(f"docs/{name}.png")
