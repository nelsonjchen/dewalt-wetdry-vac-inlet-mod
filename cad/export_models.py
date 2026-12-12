from build123d import export_step, import_step
from cad.inlet import deflector


def check(part):
    assert part.is_valid and len(part.solids()) == 1
    assert part.bounding_box().max.X > 40
    assert all(v.Z < 0 for v in part.vertices() if v.X > 1)


if __name__ == "__main__":
    for angle in (60, 65, 75):
        check(deflector(angle=angle))
    model = deflector()
    filename = "models/downward-concept.step"
    export_step(model, filename)
    restored = import_step(filename)
    check(restored)
    assert abs(restored.volume - model.volume) < 0.01
    print(restored.bounding_box())
