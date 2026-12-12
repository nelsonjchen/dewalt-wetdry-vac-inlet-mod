"""Millimetres. +X into drum, +Z up. All dimensions are illustrative."""
from build123d import Align, Axis, BuildSketch, Circle, Mode, Plane, Rectangle, extrude, revolve


def deflector(bore=44, wall=2.4, neck=20, radius=34, angle=65):
    outer = bore / 2 + wall
    if min(bore, wall, neck, radius) <= 0 or not 0 < angle <= 90:
        raise ValueError("Use positive dimensions and a sweep up to 90 degrees")
    with BuildSketch(Plane.YZ) as ring:
        Circle(outer)
        Circle(bore / 2, mode=Mode.SUBTRACT)
    tube = extrude(ring.sketch, amount=-neck)
    with BuildSketch(Plane.YZ) as hood:
        Circle(outer)
        Circle(bore / 2, mode=Mode.SUBTRACT)
        Rectangle(2 * outer, outer, align=(Align.CENTER, Align.MIN), mode=Mode.INTERSECT)
    return tube + revolve(hood.sketch, Axis((0, 0, -radius), (0, 1, 0)), angle)
