import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from cad.inlet import deflector

if __name__ == "__main__":
    vertices, triangles = deflector().tessellate(0.08, 0.1)
    points = [tuple(v) for v in vertices]
    fig = plt.figure(figsize=(8, 4))
    for index, (elevation, azimuth) in enumerate([(0, -90), (-28, -42)], 1):
        ax = fig.add_subplot(1, 2, index, projection="3d", proj_type="ortho")
        ax.add_collection3d(Poly3DCollection(
            [[points[i] for i in tri] for tri in triangles],
            facecolors="#319990", shade=True, antialiased=False, linewidths=0))
        ax.set(xlim=(-22, 55), ylim=(-26, 26), zlim=(-26, 26))
        ax.set_box_aspect((77, 52, 52))
        ax.view_init(elevation, azimuth)
        ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1, wspace=0)
    plt.savefig("docs/concept.png", dpi=120)
