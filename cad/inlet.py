"""Photo-based concept in mm. +X into drum, +Z up, +Y left from hose end."""
from dataclasses import dataclass
from build123d import Axis, Box, Cylinder, Plane, Polygon, Pos, Rot, Sphere, extrude, fillet
from build123d import Bezier, Edge, Face, Polyline, Wire, revolve


@dataclass(frozen=True)
class Dimensions:
    socket_id: float = 57.70
    lip_od: float = 68.12
    socket_depth: float = 33.84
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
    bridge_depth: float = 8.25  # legacy flat bridge
    catch_depth: float = 8.18
    crown_depth: float = 6.48
    rim_rise: float = 2.24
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
    rib_taper: float = 2.0  # estimated axial run from 14845


def drum(start, end, diameter):
    return Pos((start + end) / 2, 0, 0) * Cylinder(diameter / 2, end-start, rotation=(0, 90, 0))


def web(points, width):
    return extrude(Plane.XZ * Polygon(*points, align=None), amount=width/2, both=True)


def mount(d, *, legacy_ribs=False, smooth=False):
    r = d.barrel_od / 2
    f, c = d.flange_x, d.collar_x
    body = drum(0, c, d.barrel_od) + drum(0, d.lip_thickness, d.lip_od)
    # Outer shoulder, two intermediate rings, inner shoulder.
    for x, thickness, diameter in ((f, d.flange_thickness, d.flange_od), (d.first_ring_x, d.first_ring_thickness, d.first_ring_od),
                                    (d.second_ring_x, d.second_ring_thickness, d.second_ring_od), (c-d.collar_thickness, d.collar_thickness, d.collar_od)):
        body += drum(x, x+thickness, diameter)
    stop = c-d.collar_thickness
    if legacy_ribs:
        rib = web([(f+2,r-1), (c-1,r-1), (c-1,r+2), (f+2,r+2)], d.rib_width)
        for angle in (90, 270):
            body += Rot(X=angle) * rib
    else:
        # Cut both side ribs from one turned profile to match ring curvature.
        a, b = d.first_ring_od/2, d.second_ring_od/2
        profile = Polygon((f+2,r-1), (stop,r-1), (stop,d.collar_od/2),
                          (stop-d.rib_taper,b), (d.second_ring_x,b),
                          (d.first_ring_x+d.first_ring_thickness,a), (f+2,a), align=None)
        band = revolve(profile, Axis.X)
        body += band & (Pos(c/2,0,0)*Box(c,2*d.flange_od,d.rib_width))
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
    return finish_socket(body, d, c, smooth=smooth)


def finish_socket(body, d, c, *, smooth=False):
    r = d.barrel_od/2
    # Open bridge above socket with triangular supports.
    top = r + d.loop_height
    side_wall = (d.loop_outer-d.loop_width)/2
    if smooth:
        # Round the continuous outer shell before opening the hook window.
        # Caliper readings include the front rim and the flat entry.
        land, drop = 1.4, 0.9
        crown = top + drop + d.bridge_thickness - d.rim_rise
        depth = d.catch_depth
        # Photo 14873: divide the exposed flats equally after the round.
        corner = 1.4
        rim_width = d.loop_outer
        overhang = ((rim_width-d.loop_width)/2 - corner)/2
        shell_width = rim_width - 2*overhang
        # Extend the measured catch plane through both supports to the barrel.
        slope = (depth-d.crown_depth)/(crown-top)
        foot = depth + slope*(top-r+5)
        shell = web([(0,r-5), (foot,r-5),
                     (d.crown_depth,crown), (0,crown)], shell_width)
        shell = fillet([e for e in shell.edges().filter_by(Axis.Y)
                        if e.center().Z > crown-0.01 and e.center().X > 1], 1.5)
        shell = fillet([e for e in shell.edges().filter_by(Axis.X)
                        if e.center().Z > crown-0.01], corner)
        # Share centers and tangent points along each flat with the shell.
        # The top and side offsets differ, so the outer arcs are elliptical.
        cy, cz = shell_width/2 - corner, crown - corner
        ry, rz = corner + overhang, corner + d.rim_rise
        half = rim_width/2
        base = crown + d.rim_rise - 18
        outline = Wire([
            Edge.make_ellipse(ry, rz, Plane.YZ.shift_origin((0, cy, cz)), 0, 90),
            Edge.make_line((0, cy, cz+rz), (0, -cy, cz+rz)),
            Edge.make_ellipse(ry, rz, Plane.YZ.shift_origin((0, -cy, cz)), 90, 180),
            *Polyline((0, -half, cz), (0, -half, base),
                      (0, half, base), (0, half, cz)).edges(),
        ])
        rim = extrude(Face(outline), amount=d.lip_thickness, dir=(1,0,0))
        shell += rim
        # A flat lead-in precedes the rounded ramp to the measured throat.
        opening = web([(-1,top-20), (16,top-20), (16,top),
                       (land+drop,top), (land,top+drop), (-1,top+drop)],
                      d.loop_width)
        opening = fillet([e for e in opening.edges().filter_by(Axis.Y)
                          if 0 < e.center().X < depth], 0.6)
        shell -= opening
        body += shell
        roots = [e for e in body.edges().filter_by(Axis.X)
                 if abs(abs(e.center().Y)-rim_width/2)<0.01 and e.center().Z<r]
        body = fillet(roots, 3.0)
    else:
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


def bag_end(d, downward, *, bend_radius=0):
    start = d.collar_x
    root = start + d.neck_length
    tip = root + (6 if bend_radius else d.scoop_lead)
    r = d.neck_od / 2
    neck = drum(start, root, d.neck_od) + drum(root-1, root, d.neck_od+1.6)
    if bend_radius:
        # Support the small bag bead from the neck, mouth down.
        neck += revolve(Polygon((root-1.8,r-0.2), (root-1.8,r),
                                (root-1,r+0.8), (root-1,r-0.2), align=None), Axis.X)
    neck -= drum(start-1, root+1, d.bore)
    if bend_radius:
        # 14879: short straight root, rounded back and a tangent bill.
        # Keep the bend axis below the open edge to avoid a folded surface.
        from math import radians, sin, cos
        turn = 74
        theta = radians(turn)
        edge_height = -6
        lead = drum(root, tip, 2*r) - drum(root-1, tip+1, d.bore)
        lead &= Pos(tip, 0, r+edge_height)*Box(4*r, 3*r, 2*r)
        section = max(lead.faces().filter_by(Axis.X), key=lambda f: f.center().X)
        axis = Axis((tip, 0, -bend_radius), (0, 1, 0))
        bend = revolve(section, axis, turn)
        bill = extrude(section.rotate(axis, turn), amount=26,
                       dir=(cos(theta), 0, -sin(theta)))
        # Cut both edges with one side profile tangent to the straight lead.
        start_edge = (tip, 0, edge_height)
        end_edge = (tip+46, 0, -18)
        curve = Bezier(start_edge, (tip+19, 0, edge_height), end_edge)
        base_path = Polyline(end_edge, (tip+46,0,-45), (tip-2,0,-45),
                             (tip-2,0,edge_height), start_edge)
        trim = extrude(Face(Wire([curve, *base_path.edges()])),
                       amount=2*r, dir=(0,1,0), both=True)
        hood = lead + ((bend + bill) - trim)
        # Photo 14880: both edges of the scoop lip roll into the wall.
        lip = [e for e in hood.edges().filter_by(Axis.X)
               if abs(e.center().Z-edge_height) < 1e-5 and e.center().Y > 0]
        assert len(lip) == 2
        hood = fillet(lip, 0.8)
        return neck + (hood if downward else Rot(X=90) * hood)
    # Half cylinder with a rounded closed nose, open along one side.
    def envelope(radius):
        return drum(root, tip, 2*radius) + (
            Pos(tip, 0, 0) * Sphere(radius) & (Pos(tip+r, 0, 0) * Box(2*r, 3*r, 3*r)))
    hood = (envelope(r) - envelope(d.bore/2)) & (Pos(tip, 0, r) * Box(4*r, 3*r, 2*r))
    return neck + (hood if downward else Rot(X=90) * hood)


def inlet(d=Dimensions(), *, downward=False):
    return mount(d) + bag_end(d, downward)


def coupon(d=Dimensions(socket_depth=27.02), *, tapered=False, inner=False, fit04=False, fit05=False):
    """Engraved flange-to-collar section, with the hose-side flange on Z=0."""
    if fit05:
        return latch_coupon(d, revision=5)
    origin = d.flange_x
    span = d.collar_x-origin
    clip = Pos(origin+span/2, 0, 0) * Box(span, 2*d.flange_od, 2*d.flange_od)
    part = Rot(Y=-90) * Pos(-origin, 0, 0) * (mount(d, legacy_ribs=not fit04) & clip)
    if tapered or inner or fit04:
        part = ring_tapers(part, d, origin)
    if inner or fit04:
        # Replace the inward ledge with a 1:3 radial-to-axial transition.
        rise = 3 * (d.socket_id-d.bore)/2
        z = d.socket_depth-origin+rise/2
        part -= Pos(0,0,z) * Cone(d.socket_id/2, d.bore/2, rise)
    label = "FIT04" if fit04 else "FIT03" if inner else "FIT02" if tapered else "FIT01"
    return engrave(part, d, label, span-5)


def latch_coupon(d, *, revision=7):
    """FIT 05 through 07. Leave a short land beyond the taper for the inside ID."""
    from build123d import Cone
    rise = 3 * (d.socket_id-d.bore)/2
    end = d.socket_depth + rise + 5
    body = drum(0, end, d.barrel_od) + drum(0, d.lip_thickness, d.lip_od)
    part = Rot(Y=-90) * finish_socket(body, d, end, smooth=revision == 7)
    if revision in (6, 7):
        part = hose_fit(part, d, rise, revision)
        return engrave(part, d, f"FIT{revision:02}", end-2.5)
    part -= Pos(0,0,d.socket_depth+rise/2) * Cone(d.socket_id/2, d.bore/2, rise)
    return engrave(part, d, "FIT05", end-2.5)


def engrave(part, d, label, height):
    # Recess the label on the inner wall beyond the hose stop.
    from math import degrees, atan2
    from build123d import Text, FontStyle
    offsets = (-6, -3.4, -1, 3.2, 6.5)
    if len(label) == 6:
        offsets = (-8, -5.4, -3, 1.2, 4.5, 8.2)
    for letter, offset in zip(label, offsets, strict=True):
        glyph = extrude(Text(letter, 4, font_style=FontStyle.BOLD), amount=1)
        # Place each character tangent to the bore at uniform depth.
        cutter = Pos(0, d.bore/2+0.5, height) * Rot(X=90) * glyph
        part -= Rot(Z=-degrees(atan2(offset,d.bore/2))) * cutter
    return part


def ring_tapers(part, d, origin, *, full=False):
    from build123d import Cone
    rings = [(d.first_ring_x, d.first_ring_od, d.first_ring_gap),
             (d.second_ring_x, d.second_ring_od, d.ring_gap)]
    if full:
        rings.extend([(d.flange_x, d.flange_od, d.flange_gap),
                      (d.collar_x-d.collar_thickness, d.collar_od, d.collar_gap)])
    for x, od, gap in rings:
        # Keep the ring OD and upper shoulder. The flange supports the
        # first cone where the radial projection exceeds the gap.
        rise = min(gap, (od-d.barrel_od)/2)
        z = x-origin-rise/2
        cone = Cone(od/2-rise, od/2, rise)
        core = Cylinder(d.barrel_od/2-0.5, rise+2)
        ramp = Pos(0,0,z) * (cone-core)
        if full and x == d.flange_x:
            # The hook reaches the flange. Leave the full slot plus 1 mm
            # per side open on the latch side (-X in print coordinates).
            ramp -= Pos(-od/4,0,z) * Box(od/2,d.loop_width+2,rise+2)
        part += ramp
    return part


def hose_fit(part, d, rise, revision):
    from build123d import Cone
    from build123d import Cylinder
    radius = 58.10/2
    part -= Pos(0,0,(d.socket_depth-1)/2) * Cylinder(radius, d.socket_depth+1)
    part -= Pos(0,0,d.socket_depth+rise/2) * Cone(radius, d.bore/2, rise)
    if revision == 7:
        # Round the two slot roots after cutting the final hose bore.
        root_x = -(radius**2 - (d.loop_width/2)**2)**0.5
        roots = [e for e in part.edges().filter_by(Axis.Z)
                 if abs(e.center().X-root_x) < 0.01
                 and abs(e.length-d.latch_recess) < 0.01]
        assert len(roots) == 2
        part = fillet(roots, 1.2)
    return part


def combined_mount(d):
    """FIT 04 exterior and FIT 07 socket, without coupon engravings."""
    upright = Rot(Y=-90) * mount(d, smooth=True)
    upright = ring_tapers(upright, d, 0, full=True)
    return Rot(Y=90) * hose_fit(upright, d, 3*(d.socket_id-d.bore)/2, 7)
