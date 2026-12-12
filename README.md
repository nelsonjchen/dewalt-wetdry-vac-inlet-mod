# DeWalt wet/dry vacuum inlet

The stock scoop sends hair toward one side of the filter bag. The goal is to
direct it down so more of the bag fills before a clump blocks the inlet.

![Side and underside of the proposed open scoop](docs/concept.png)

**Unmeasured concept.** The [STEP](models/downward-concept.step) shows only
the neck and open scoop. The hose lock, drum mount, seal and bag retention
features still need measurements. Bag filling and physical fit are untested.

The five local photos in `reference/14822.webp` through `14826.webp` came
from [Redirect Vacuum Inlet](chatgpt-conversation://6b1d8fd1-03f4-83e8-be3f-d814994c7081).
They establish the open shape. All defaults in [cad/inlet.py](cad/inlet.py)
are guesses in mm and degrees. The 65° arc describes the hood, not measured airflow.

Start with the [measurement checklist](docs/measurements.md). Check whether
the original part can seat and lock a quarter turn around before copying the mount.

## Development

Run from the repo root with Python 3.13 and uv.

```sh
uv sync --locked
uv run --locked -m cad.export_models
uv run --locked -m cad.preview
uv run --locked ocp-viewer --host 127.0.0.1 --port 3941
```

With the viewer running, run `uv run --locked -m cad.view` in another terminal.
The exporter checks three angles and reads the default STEP back to compare volume.
