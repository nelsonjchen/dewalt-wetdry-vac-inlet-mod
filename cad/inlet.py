"""Photo-based concept in mm. +X into drum, +Z up, +Y left from hose end."""
from dataclasses import dataclass
from build123d import Axis, Box, Cylinder, Plane, Polygon, Pos, Rot, Sphere, extrude, fillet
from build123d import Bezier, Face, Polyline, Wire, revolve


@dataclass(frozen=True)
class Dimensions:
    socket_id: float = 57.70
    lip_od: float = 68.12
    socket_depth: float = 27.02
    barrel_od: float = 62.86
    lip_thickness: float = 2.43
    flange_gap: float = 15.64

    @property
    def flange_x(self):
        return self.lip_thickness + self.flange_gap

    # Remaining dimensions provisional. Preserve approximate wall and rib sizes.
    shoulder_radial: float = 0.5

    @property
    def bore(self):
        return self.socket_id - 2*self.shoulder_radial

    flange_od: float = 73.49
    flange_thickness: float = 3.69
    first_ring_gap: float = 2.0

    @property
    def first_ring_x(self):
        return self.flange_x + self.flange_thickness + self.first_ring_gap

    first_ring_od: float = 68.60
    first_ring_thickness: float = 2.61
    ring_gap: float = 5.69
    second_ring_od: float = 68.59
    second_ring_thickness: float = 2.75
    collar_gap: float = 7.56
    collar_od: float = 67.35
    collar_thickness: float = 2.68

    @property
    def second_ring_x(self):
        return self.first_ring_x + self.first_ring_thickness + self.ring_gap

    @property
    def collar_x(self):
        return self.second_ring_x + self.second_ring_thickness + self.collar_gap + self.collar_thickness

    neck_od: float = 61.7
    neck_length: float = 18
    scoop_lead: float = 10
    loop_width: float = 20.42
    loop_outer: float = 29.94
    bridge_depth: float = 8.25
    bridge_thickness: float = 4.8
    loop_height: float = 5.88
    latch_recess: float = 6.25
    tab_span: float = 70.32
    # Provisional crest lengths from photos 14839–42.
    latch_flat: float = 0.7
    small_flat: float = 0.32
    small_overlap: float = 1.34  # estimated half collar, photo 14843
    peak_offset: float = 0.0  # positive shifts both peaks toward the latch

    def peak_radius(self, sign):
        return self.tab_span/2 + sign*self.peak_offset

    tab_width: float = 8.11
    tab_length: float = 6.46
    small_tab_length: float = 3.0
    small_tab_width: float = 8.0  # interpreting "8pmm"
    block_width: float = 3.44
    block_length: float = 5.01
    key_span: float = 72.86

    @property
    def block_height(self):
        return self.key_span - (self.first_ring_od + self.barrel_od) / 2
    rib_width: float = 2.29


def drum(start, end, diameter):
    return Pos((start + end) / 2, 0, 0) * Cylinder(diameter / 2, end-start, rotation=(0, 90, 0))


def web(points, width):
    return extrude(Plane.XZ * Polygon(*points, align=None), amount=width/2, both=True)


def mount(d):
    r = d.barrel_od / 2
    f, c = d.flange_x, d.collar_x
    body = drum(0, c, d.barrel_od) + drum(0, d.lip_thickness, d.lip_od)
    # Outer shoulder, two intermediate rings, inner shoulder.
    for x, thickness, diameter in ((f, d.flange_thickness, d.flange_od), (d.first_ring_x, d.first_ring_thickness, d.first_ring_od),
                                    (d.second_ring_x, d.second_ring_thickness, d.second_ring_od), (c-d.collar_thickness, d.collar_thickness, d.collar_od)):
        body += drum(x, x+thickness, diameter)
    rib = web([(f+2,r-1), (c-1,r-1), (c-1,r+2), (f+2,r+2)], d.rib_width)
    stop = c-d.collar_thickness
    # With the latch up, only the left and right sides have axial ribs.
    for angle in (90, 270):
        body += Rot(X=angle) * rib
    for angle, length, width in ((0, d.tab_length, d.tab_width),
                                 (180, d.small_tab_length, d.small_tab_width)):
        start = stop-length
        overlap = d.small_overlap if angle == 180 else 0
        finish = stop+overlap
        flat = d.latch_flat if angle == 0 else d.small_flat
        peak = d.peak_radius(1 if angle == 0 else -1)
        # Revolve the ramp so the entire heel follows the collar circumference.
        # The final quadratic meets both the straight ramp and collar tangentially.
        heel = 0.6
        radius = d.collar_od/2
        slope = (peak-radius)/(length+overlap-flat-heel/2)
        join = (finish-heel, radius+slope*heel/2)
        path = Polyline((start,r-1), (start,peak), (start+flat,peak), join)
        blend = Bezier(join, (finish-heel/2,radius), (finish,radius))
        base = Polyline((finish,radius), (finish,r-1), (start,r-1))
        profile = Face(Wire([*path.edges(), blend, *base.edges()]))
        profile = profile.fillet_2d(0.18, [v for v in profile.vertices() if abs(v.Y-peak)<1e-6])
        lug = revolve(profile, Axis.X) & (Pos((start+finish)/2,0,r+2)*Box(length+overlap+1,width,10))
        if angle == 180:
            # Photos 14837–38 show a discrete block and no connecting rib.
            left = f+d.flange_thickness
            right = left+d.block_length
            high = r+d.block_height
            block = web([(left,r-1), (right,r-1), (right,high), (left,high)], d.block_width)
            body += Rot(X=angle) * (block + lug)
            continue
        body += Rot(X=angle) * lug
    # Open bridge above socket with triangular supports.
    top = r + d.loop_height
    side_wall = (d.loop_outer-d.loop_width)/2
    bridge = Pos(d.bridge_depth/2, 0, top+d.bridge_thickness/2) * Box(
        d.bridge_depth, d.loop_outer, d.bridge_thickness)
    bridge = fillet(bridge.edges().filter_by(Axis.X), 1.2)
    for side in (-1, 1):
        cheek = web([(0,r-4), (13,r-4), (13,r-2), (d.bridge_depth,top+1), (0,top+1)], side_wall)
        body += Pos(0, side*(d.loop_width+side_wall)/2, 0) * cheek
    body += bridge
    # The circular rim resumes behind the latch opening (photo 14835).
    relief = Pos((d.latch_recess-1)/2, 0, top/2) * Box(
        d.latch_recess+1, d.loop_width, top)
    body -= relief
    return body - drum(-1, d.socket_depth, d.socket_id) - drum(d.socket_depth, c+1, d.bore)


def bag_end(d, downward):
    start = d.collar_x
    root = start + d.neck_length
    tip = root + d.scoop_lead
    r = d.neck_od / 2
    neck = drum(start, root, d.neck_od) + drum(root-1, root, d.neck_od+1.6)
    neck -= drum(start-1, root+1, d.bore)
    # Half cylinder with a rounded closed nose, open along one side.
    def envelope(radius):
        return drum(root, tip, 2*radius) + (
            Pos(tip, 0, 0) * Sphere(radius) & (Pos(tip+r, 0, 0) * Box(2*r, 3*r, 3*r)))
    hood = (envelope(r) - envelope(d.bore/2)) & (Pos(tip, 0, r) * Box(4*r, 3*r, 2*r))
    return neck + (hood if downward else Rot(X=90) * hood)


def inlet(d=Dimensions(), *, downward=False):
    return mount(d) + bag_end(d, downward)


def coupon(d=Dimensions()):
    """Engraved flange-to-collar section, with the hose-side flange on Z=0."""
    span = d.collar_x-d.flange_x
    clip = Pos(d.flange_x+span/2, 0, 0) * Box(span, 2*d.flange_od, 2*d.flange_od)
    part = Rot(Y=-90) * Pos(-d.flange_x, 0, 0) * (mount(d) & clip)
    # Engrave only the coupon, on the inner wall above the bore step.
    from math import degrees, atan2
    from build123d import Text, FontStyle
    for letter, offset in zip("FIT01", (-6, -3.4, -1, 3.2, 6.5)):
        glyph = extrude(Text(letter, 4, font_style=FontStyle.BOLD), amount=1)
        # Place each character tangent to the bore at uniform depth.
        cutter = Pos(0, d.bore/2+0.5, span-5) * Rot(X=90) * glyph
        part -= Rot(Z=-degrees(atan2(offset,d.bore/2))) * cutter
    return part
