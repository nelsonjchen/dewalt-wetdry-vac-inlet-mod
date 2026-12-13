from build123d import export_step, import_step
from cad.inlet import Dimensions, inlet, drum


def check(part, d, downward):
    assert part.is_valid and len(part.solids()) == 1
    for gauge in (drum(-1, d.socket_depth-0.01, d.socket_id-0.1),
                  drum(0, d.collar_x+d.neck_length, d.bore-0.1)):
        overlap = part & gauge
        assert overlap is None or overlap.volume < 1e-5
    probe = (d.bore+d.socket_id)/4
    assert not part.is_inside((d.socket_depth-0.01, probe, 0))
    assert part.is_inside((d.socket_depth+0.01, probe, 0))
    for radius, inside in [(d.socket_id/2, False), (d.lip_od/2, True)]:
        assert part.is_inside((1, radius-0.01, 0)) == inside
        assert part.is_inside((1, radius+0.01, 0)) != inside
    for x, radius in [(d.lip_thickness, (d.barrel_od+d.lip_od)/4),
                      (d.flange_x, (d.barrel_od+d.flange_od)/4)]:
        assert part.is_inside((x-0.01, radius, 0)) == (x == d.lip_thickness)
        assert part.is_inside((x+0.01, radius, 0)) == (x == d.flange_x)
    # Sample halfway between ribs so the clear gap is unobstructed.
    p = (d.barrel_od/2+1)/2**0.5
    for delta in (-0.01, 0.01):
        assert part.is_inside((d.flange_x+1, d.flange_od/2+delta, 0)) == (delta < 0)
        assert part.is_inside((d.flange_x+d.flange_thickness+delta, p, p)) == (delta < 0)
        assert part.is_inside((d.first_ring_x+delta, p, p)) == (delta > 0)
    for delta in (-0.01, 0.01):
        assert part.is_inside((d.first_ring_x+1, d.first_ring_od/2+delta, 0)) == (delta < 0)
        end = d.first_ring_x+d.first_ring_thickness
        assert part.is_inside((end+delta, p, p)) == (delta < 0)
        assert part.is_inside((d.second_ring_x+delta, p, p)) == (delta > 0)
    for delta in (-0.01, 0.01):
        assert part.is_inside((d.second_ring_x+1, d.second_ring_od/2+delta, 0)) == (delta < 0)
        end = d.second_ring_x+d.second_ring_thickness
        assert part.is_inside((end+delta, p, p)) == (delta < 0)
        assert part.is_inside((end+d.collar_gap+delta, p, p)) == (delta > 0)
        assert part.is_inside((d.collar_x-1, d.collar_od/2+delta, 0)) == (delta < 0)
        assert part.is_inside((d.collar_x+delta, p, p)) == (delta < 0)
    mid = d.lip_thickness + d.flange_gap/2
    assert part.is_inside((mid, d.barrel_od/2-0.01, 0))
    assert not part.is_inside((mid, d.barrel_od/2+0.01, 0))
    # Check the side ribs and the clear barrel behind both locking tabs.
    for x in (d.second_ring_x-2, d.second_ring_x+d.second_ring_thickness+0.2):
        for side in (-1, 1):
            radial = side*(d.barrel_od/2+1)
            assert not part.is_inside((x, 0, radial))
            for delta in (-0.01, 0.01):
                assert part.is_inside((x, radial, d.rib_width/2+delta)) == (delta < 0)
    # Probe both sides of the ramp where the through-rib used to protrude.
    for sign, length, width in ((1, d.tab_length, d.tab_width),
                                (-1, d.small_tab_length, d.small_tab_width)):
        overlap = d.small_overlap if sign == -1 else 0
        x = d.collar_x-d.collar_thickness+overlap-1
        flat = d.latch_flat if sign == 1 else d.small_flat
        peak = d.peak_radius(sign)
        surface = d.collar_od/2 + 0.7*(peak-d.collar_od/2)/(length+overlap-flat-0.3)
        # Check immediately before and after the joint, including both corners.
        for y in (0, width/2-0.01, -width/2+0.01):
            height = ((d.collar_od/2)**2-y**2)**0.5
            for offset in (-0.01, 0.01):
                for depth in (-0.002, 0.002):
                    point = (x+1+offset, y, sign*(height+depth))
                    assert part.is_inside(point) == (depth < 0)
        start = d.collar_x-d.collar_thickness-length
        z = sign*(d.barrel_od/2+1)
        for delta in (-0.01, 0.01):
            assert part.is_inside((start+0.21, 0, sign*(peak+delta))) == (delta < 0)
            assert part.is_inside((start+1, width/2+delta, z)) == (delta < 0)
            assert part.is_inside((start+delta, width/4, z)) == (delta > 0)
        assert part.is_inside((x, 0, sign*(surface-0.05)))
        assert not part.is_inside((x, 0, sign*(surface+0.05)))
    left = d.flange_x+d.flange_thickness
    key_x = d.first_ring_x + d.first_ring_thickness/2
    for delta in (-0.01, 0.01):
        assert part.is_inside((key_x, 0, d.first_ring_od/2+delta)) == (delta < 0)
        key_z = d.first_ring_od/2 - d.key_span - delta
        assert part.is_inside((key_x, 0, key_z)) == (delta < 0)
    for delta in (-0.01, 0.01):
        assert part.is_inside((left+1, d.block_width/2+delta, -d.barrel_od/2-1)) == (delta < 0)
        assert part.is_inside((left+d.block_length+delta, 0, -d.barrel_od/2-1)) == (delta < 0)
    assert part.is_inside((d.first_ring_x-1, 0, -d.barrel_od/2-3))
    assert not part.is_inside((d.second_ring_x-2, 0, -d.barrel_od/2-1))
    under = d.barrel_od/2 + d.loop_height
    x = (d.latch_recess + d.bridge_depth)/2
    for delta in (-0.01, 0.01):
        assert part.is_inside((x, 0, d.barrel_od/2+delta)) == (delta < 0)
        assert part.is_inside((x, 0, under+delta)) == (delta > 0)
        mid = under+d.bridge_thickness/2
        assert part.is_inside((d.bridge_depth+delta, 0, mid)) == (delta < 0)
        for sign in (-1, 1):
            assert part.is_inside((1, sign*(d.loop_outer/2+delta), mid)) == (delta < 0)
    for sign in (-1, 1):
        for delta in (-0.01, 0.01):
            y = sign*(d.loop_width/2 + delta)
            assert part.is_inside((1, y, under-2)) == (delta > 0)
    for delta in (-0.01, 0.01):
        assert part.is_inside((1, 0, under+delta)) == (delta > 0)
        assert part.is_inside((1, 0, under+d.bridge_thickness+delta)) == (delta < 0)
    lip = (d.socket_id+d.barrel_od)/4
    assert not part.is_inside((d.latch_recess-0.1, 0, lip))
    assert part.is_inside((d.latch_recess+0.1, 0, lip))
    assert part.is_inside((1, 0, -lip))
    x = d.collar_x+d.neck_length+1
    r = (d.neck_od+d.bore)/4
    assert part.is_inside((x, 2, r)) == downward
    assert part.is_inside((x, -r, -2)) != downward


if __name__ == "__main__":
    d = Dimensions()
    for downward, name in [(False, "stock"), (True, "downward")]:
        model = inlet(d, downward=downward)
        check(model, d, downward)
        filename = f"models/{name}-concept.step"
        export_step(model, filename)
        restored = import_step(filename)
        check(restored, d, downward)
        assert abs(restored.volume - model.volume) < 0.01
        print(filename, restored.bounding_box())

    from build123d import export_stl
    from cad.inlet import coupon
    d = Dimensions(socket_depth=27.02)  # preserve historical coupons
    for tapered, inner, fit04, base in [(False, False, False, "models/bucket-fit"),
                                 (True, False, False, "models/bucket-fit-02"),
                                 (True, True, False, "models/bucket-fit-03"),
                                 (True, True, True, "models/bucket-fit-04")]:
        model = coupon(d, tapered=tapered, inner=inner, fit04=fit04)
        export_step(model, base+".step")
        restored = import_step(base+".step")
        for part in (model, restored):
            assert part.is_valid and len(part.solids()) == 1
            assert abs(part.volume - model.volume) < 0.01
            assert abs(part.bounding_box().min.Z) < 1e-5
            assert abs(part.bounding_box().max.Z - (d.collar_x-d.flange_x)) < 1e-5
            if fit04:
                stop = d.collar_x-d.collar_thickness
                for x, od in [(d.first_ring_x-1, d.first_ring_od),
                              (d.second_ring_x- d.ring_gap/2, (d.first_ring_od+d.second_ring_od)/2),
                              (stop-d.rib_taper-1, d.second_ring_od),
                              (stop-d.rib_taper/2, (d.second_ring_od+d.collar_od)/2)]:
                    for sign in (-1, 1):
                        for delta in (-0.005, 0.005):
                            assert part.is_inside((0, sign*(od/2+delta), x-d.flange_x)) == (delta < 0)
            if inner:
                for dz in (0.03, 0.75, 1.47):
                    radius = d.socket_id/2 - dz/3
                    z = d.socket_depth-d.flange_x+dz
                    assert not part.is_inside((radius-0.005, 0, z))
                    assert part.is_inside((radius+0.005, 0, z))
            for x, od in [(d.first_ring_x, d.first_ring_od), (d.second_ring_x, d.second_ring_od)]:
                for offset in (-0.05, 0.05):
                    p = (od/2-1+offset)/2**0.5
                    assert part.is_inside((p,p,x-d.flange_x-1)) == (tapered and offset < 0)
        assert export_stl(model, base+".stl", tolerance=0.02, angular_tolerance=0.08)
        print(base, model.volume)

    from cad.inlet import latch_coupon
    for rev in (5, 6, 7):
        d = Dimensions() if rev == 7 else Dimensions(socket_depth=27.02)
        socket_id = d.socket_id if rev == 5 else 58.10
        base = f"models/latch-fit-{rev:02}"
        model = latch_coupon(d, revision=rev)
        export_step(model, base+".step")
        restored = import_step(base+".step")
        for part in (model, restored):
            assert part.is_valid and len(part.solids()) == 1
            assert abs(part.volume-model.volume) < 0.01
            assert abs(part.bounding_box().min.Z) < 1e-5
            assert abs(part.bounding_box().max.Z-(d.socket_depth+1.5+5)) < 1e-5
            for delta in (-0.01, 0.01):
                for z in (1, d.socket_depth-0.01):
                    assert part.is_inside((0,socket_id/2+delta,z)) == (delta > 0)
                throat = d.barrel_od/2 + d.loop_height
                assert part.is_inside((-throat-delta,0,3)) == (delta > 0)
                if rev == 7:
                    assert part.is_inside((-throat-0.9-delta,0,1)) == (delta > 0)
                    assert part.is_inside((-throat-4.5,0,d.lip_thickness+delta)) == (delta < 0)
                    assert part.is_inside((-throat-0.9-4.80-delta,0,1)) == (delta < 0)
                    for sign in (-1, 1):
                        assert part.is_inside((-35,sign*(29.94/2+delta),1)) == (delta < 0)
                    # The crown round ends the plane before the theoretical corner.
                    for height in (0.01, 1, 2.4):
                        rear = 8.18 - height*(8.18-6.48)/3.46
                        for y in (-11, 0, 11):
                            assert part.is_inside((-throat-height,y,rear+delta)) == (delta < 0)
                else:
                    assert part.is_inside((-throat-delta,0,1)) == (delta > 0)
                for dz in (0.03, 0.75, 1.47):
                    radius = socket_id/2 - dz*(socket_id-d.bore)/3 + delta
                    assert part.is_inside((0,radius,d.socket_depth+dz)) == (delta > 0)
                assert part.is_inside((-d.barrel_od/2+1, 0, d.latch_recess+delta)) == (delta > 0)
                assert part.is_inside((-d.barrel_od/2-2, d.loop_width/2+delta, 1)) == (delta > 0)
        assert export_stl(model, base+".stl", tolerance=0.02, angular_tolerance=0.08)
