# DeWalt Wet/Dry Vac Downward Inlet for Dust Bags

On the vacuum used for this project, the hose enters near the center of
the collection bag, but the stock scoop sends hair toward one end. This
replacement aims the scoop down to test whether more of the bag gets used.

## Full prototypes

| Design | Print | CAD |
| --- | --- | --- |
| FIT 08D · downward outlet | [STL](models/full-downward.stl) | [STEP](models/full-downward.step) |
| FIT 08S · sideways comparison | [STL](models/full-sideways.stl) | [STEP](models/full-sideways.step) |

The FIT 04 bucket coupon seated and the FIT 07 hose latch engaged on the
original vacuum. The complete assembly, bag clearance and effect on hair
distribution still need testing. The scoop profile is estimated from photos.
This is an independent prototype. Compatibility across DeWalt models is unknown.

Print at 100% with the hose mouth on the bed. The STL files are already
oriented this way. Start with 0.20 mm layers and three walls for a fit test.
Preview supports at the latch and tabs. The rings have built-in tapers.
Check the bag collar, hose release and filter clearance with the lid seated.

## Build and inspect

Use Python 3.13 and uv from the repository root.

```sh
uv sync --locked
uv run --locked -m cad.full
uv run --locked ocp-viewer --host 127.0.0.1 --port 3941
```

Run `uv run --locked -m cad.full --view` in another terminal to compare
both models in [OCP Viewer](http://127.0.0.1:3941/viewer).
See [measurements](docs/measurements.md) and [CAD parameters](cad/inlet.py).
Numbered reference photos are local design notes and are omitted from the repository.

## Earlier concepts and fit tests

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

### Rebuild earlier versions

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

### FIT 02

[STL](models/bucket-fit-02.stl) · [STEP](models/bucket-fit-02.step) ·
`uv run --locked -m cad.view --tapered`

Keep the wide flange down. Permanent 45° tapers under both intermediate
rings preserve their outside diameters and upper faces. The first starts
on the flange, the second on the barrel. Check seating and stiffness
against FIT 01 because the grooves are shallower. Inspect the key, tabs
and upper collar in the slicer for local support.

### FIT 03

[STL](models/bucket-fit-03.stl) · [STEP](models/bucket-fit-03.step) ·
`uv run --locked -m cad.view --inner`

Uses FIT 02's outer tapers with a 1.5 mm tall taper replacing the 0.5 mm
internal ledge. Keep the wide flange down. At 0.2 mm layers the inward
offset is about 0.067 mm per layer. Check support preview before printing.

### FIT 04

[STL](models/bucket-fit-04.stl) · [STEP](models/bucket-fit-04.step) ·
`uv run --locked -m cad.view --fit04`

Both side ribs follow the outside of the first two rings, then taper
to collar height. Retains FIT 03's flange-down print orientation and tapers.

**First physical fit.** The printed FIT 04 seated in the bucket and the
hose entered and stopped in the shortened bore. The full socket and latch
still need testing. Preserve FIT 04 as the reference for mount changes.

### FIT 05 — hose latch only

[STL](models/latch-fit-05.stl) · [STEP](models/latch-fit-05.step) ·
`uv run --locked -m cad.view --fit05`

Print hose mouth down at 100%. The 57.70 mm socket stays straight for
27.02 mm before the 1.50 mm taper. A 5 mm extension carries the engraving.
Check bridging across the 20.42 mm latch recess in slicer preview.
Clear any strands and test insertion, latch engagement, twist and release.
This coupon omits all bucket features. Physical fit pending.

### FIT 06 — socket clearance trial

[STL](models/latch-fit-06.stl) · [STEP](models/latch-fit-06.step) ·
`uv run --locked -m cad.view --fit06`

Print with FIT 05 settings, mouth down. The 58.10 mm socket retains
27.02 mm straight depth, then tapers over 1.50 mm to 56.70 mm. The latch
is unchanged. Check insertion with the catch held clear, then engagement
and release. Physical fit pending.

### FIT 07 — corrected depth

[STL](models/latch-fit-07.stl) · [STEP](models/latch-fit-07.step) ·
`uv run --locked -m cad.view --fit07`

Print mouth down. Same 58.10 mm ID as FIT 06. The straight
wall now runs 33.84 mm before the 1.50 mm taper and 5 mm label section.
FIT 07 has a flat entry followed by a 0.9 mm ramp with 0.6 mm blends.
The lip rises 2.24 mm above the bridge. The finished front rim is 4.80 mm across
the top and 4.76 mm on each side, including the flange. The support blend is estimated at 1.5 mm. The rear face runs from
6.48 mm at the crown to 8.18 mm at the catch, measured from the mouth.
Check for a click and easy release.
