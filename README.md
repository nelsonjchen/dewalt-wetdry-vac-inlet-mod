# DeWalt wet/dry vacuum inlet

Recreate the stock sideways inlet first, then test whether turning only the
scoop downward helps hair spread through the filter bag.

![Stock concept from hose and bag sides](docs/concept.png)

The [stock concept](models/stock-concept.step) has a stepped hose socket,
latch loop, flange, rings, ribs and two retention tabs. With the
loop up, the scoop opens left when viewed from the hose. The
[downward concept](models/downward-concept.step) rotates only the scoop.

Measured features include socket mouth ID, shoulder depth, lip OD and thickness,
smooth barrel OD, clear gap from lip to flange, latch opening width,
bridge thickness, rim setback, loop outside width, center clearance and bridge depth. The large flange OD, thickness and gap to the first ring are also measured.
Both thin ring diameters, thicknesses and gaps to the next ring or collar are measured.
The final collar OD and thickness are measured. See the measurement notes for
the 0.35 mm overall length discrepancy. Other dimensions in [cad/inlet.py](cad/inlet.py) are estimates.
X starts at the hose mouth and increases into the drum. The measured tab is provisionally assigned to the latch side. The opposite tab measures about 8 × 3 mm. The possible locating key has measured width and length and a height derived from its span to the opposite ring. Tab
clocking and engagement need confirmation. The bag neck and rounded hood
are placeholders. Neither model has been fit tested.

Local photos 14822–14826 in `reference/` came from
[Redirect Vacuum Inlet](chatgpt-conversation://6b1d8fd1-03f4-83e8-be3f-d814994c7081).
Photos 14828–14832 show the removed part.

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
Add `--downward` to the view command for the alternate scoop.
The exporter checks both solids, socket clearance, stop, scoop orientation
and STEP round-trip volume.

## Bucket fit coupon

Run `uv run --locked -m cad.view --coupon` to inspect the
[STEP](models/bucket-fit.step). The [STL](models/bucket-fit.stl) sits on
the wide flange. FIT 01 is recessed 0.5 mm into the inner wall. Print at 100% using the intended final material. Check
the slicer for unsupported ring undersides, tabs and key. Remove support
and stray strands from all grooves before testing. Align the key with
the notch, check seating and removal without forcing it. The coupon
tests the mount only. Shortening the barrel can change its stiffness.
