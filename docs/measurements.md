# Stock inlet measurements

Record mm, instrument and uncertainty. Mark top while installed. Use the
inside drum wall as the depth datum and describe clock positions looking
from outside into the drum.

| Order | What to capture | Reading |
|---|---|---|
| 1 | Model label and straight-on photos of both ends with top marked | Pending |
| 2 | Drum opening diameter, wall thickness, notch width, depth and clock position | Pending |
| 3 | Mating barrel OD, flange OD and thickness, seal section, locking tabs and seating gap | Pending |
| 4 | Hose socket, calipers from front face | Mouth ID 57.70 mm, front lip OD 68.12 mm, straight wall depth 33.84 mm |
| 5 | Clear bore ID, bag neck OD and length, retaining lip OD and distance from wall | Pending |
| 6 | Scoop reach from wall, available clearance to filter and bag when installed | Pending |

Check the stock part for alternate locked positions. If a replacement is needed,
test the mounting interface and bag collar with short coupons before a full print.

## Removed inlet photos

Local JPEGs in `reference/`. No dimensions inferred from the background caliper.

- 14828 and 14831 show the hose socket and internal step. Looking into
  the hose end with the rectangular latch loop at 12 o'clock, the opening
  is on the left (roughly 9 o'clock). Verify loop position when locked
  in the drum. If upright, rotate only the scoop 90° counterclockwise
  in this view to put the opening at 6 o'clock.
- 14829 and 14830 show the closed back and open face of the rounded scoop.
  Check for a separable joint at the thin raised line near the scoop root.
  The line alone does not establish that the parts detach.
- 14832 shows circumferential rings, axial ribs and projecting tabs.
  Measure each ring face from the hose mouth and identify which faces
  contact the drum before assigning their functions.
- 14835 shows the interrupted socket rim under the latch bridge. Measure
  from the front face to the curved edge inside the slot. The measured
  setback is 6.25 mm. Bridge depth along the socket axis is 8.25 mm.

## Socket assumptions

The shoulder looks small, possibly 0.5 mm or less. Interpreting that as
radial height gives a provisional 56.70 mm bore. The latch may set actual
hose travel. Check latched insertion depth separately. Caliper uncertainty
and socket taper are unknown. The front lip OD excludes the latch loop.
The barrel, rings, flange and bag neck were resized provisionally to clear
the measured socket and preserve the approximate wall and rib thicknesses.

## Hose-side exterior

Caliper readings in mm, using the colored guides in `uv run --locked -m cad.measure`.

- Orange lip thickness 2.43. Reported as −2.43 and added as positive thickness.
- Blue smooth barrel OD 62.86.
- Clear gap between lip and first flange 15.64. The purple distance from
  the front face to the near flange face is derived as 2.43 + 15.64 = 18.07.
  Access was awkward. Measurement uncertainty is unknown.

## Latch caliper readings

With the latch upright in `uv run --locked -m cad.latch`, blue is 20.42 mm
between inner side walls, orange is 4.80 mm through the top bar vertically,
and purple is 6.25 mm from the front face to the recessed rim.

With `uv run --locked -m cad.latch --outside`, orange is 29.94 mm outside
width, blue is 5.88 mm center clearance and purple is 8.25 mm bridge depth.
Assuming symmetry, each side wall is (29.94 − 20.42)/2 = 4.76 mm.
The bridge extends 2.00 mm past the recessed rim along the socket axis.

## Bucket retention

Large flange OD 73.49 mm, axial thickness 3.69 mm and clear gap to the
first thin ring 2 mm (calipers). From the hose face, the flange ends at
21.76 mm and the first thin ring starts at 23.76 mm.

First thin ring OD 68.60 mm, thickness 2.61 mm, clear gap to second ring
5.69 mm. The first ends at 26.37 mm and the second starts at 32.06 mm.
Use `uv run --locked -m cad.rings --second` for the second ring and gap
to the collar. Measure between ribs, away from the locking tabs.

Second thin ring OD 68.59 mm, thickness 2.75 mm, gap to final collar
7.56 mm. Both rings may share a nominal size. Keep individual measurements
pending confirmation. The second ring ends at 34.81 mm and the collar
starts at 42.37 mm from the front face. Use `uv run --locked -m cad.collar`.

Final collar OD 67.35 mm and thickness 2.68 mm. Direct hose face to
bag-side collar face reading 45.40 mm. The CAD uses the individual
measurements totaling 45.05 mm.

The outside span from flange front to collar back measured 27.15 mm
(`uv run --locked -m cad.collar --check`), 0.17 mm over the modeled
26.98 mm. Subtracting that span from 45.40 mm implies 18.25 mm from
hose face to flange front, 0.18 mm over the modeled 18.07 mm.
These comparisons do not isolate an individual feature. Keep the raw
dimensions pending repeat measurements or a physical fit check.

## Locking tabs and ribs

Two tabs confirmed. Caliper readings from the isometric detail in
`uv run --locked -m cad.tabs` are 8.11 mm tab width, 6.46 mm axial
length to the collar and 2.29 mm rib width. Photo 14836 and the owner
confirm the longer tab is on the latch side. Provisionally assign the
earlier readings to that tab. Opposite tab length 3 mm, width interpreted
as 8 mm from “8pmm”. Heights and ramps remain provisional. Photos 14837
and 14838 show a separate block on the small-tab side and a smooth gap
between rings. Use
`uv run --locked -m cad.tabs --small` to measure its width and axial length.

The possible locating key is 3.44 mm across and 5.01 mm axially.
The measured span is 72.86 mm, giving a key radius of 38.56 mm and
a height of 7.13 mm assuming the same barrel OD under the rings.
Check alignment with the bucket notch before assigning function.
Use `uv run --locked -m cad.key` for an outside span across the key
and opposite first ring. Assuming concentricity, subtract 34.30 mm
for the ring radius and 31.43 mm for the assumed barrel radius.

## Tab profiles

Measured outside span across the two peaks is 70.32 mm. Assuming equal
radii gives 35.16 mm from the axis, or 3.73 mm above the modeled barrel.
The individual heights are unresolved. Adjust peak_offset to redistribute
height without changing the span. Photos 14839–40 show the latch side and
14841–42 the key side. The short crests (0.70 and 0.32 mm), 0.18 mm
roundovers and ramps ending at collar radius are approximations.
Compare the two sections in the same orientation with
`uv run --locked -m cad.profiles`.

Photo 14843 shows the small ramp continuing onto the collar. Keep the
3 mm exposed length and estimate another 1.34 mm over the 2.68 mm collar.
The blue latch-side ramp still ends at the near face. Both profiles use
a provisional 0.6 mm tangent transition into the collar surface.

Photo 14844 and owner confirmation place the two axial ribs at 3 and 9
o'clock with the hose latch up. Neither locking tab has a connecting rib.
The bottom locating key remains separate from the small tab.

Photo 14845 shows both side rib heights should follow the ring diameters.
The 2 mm axial taper into the final collar is estimated. FIT 04 and both
full inlets use this profile. FIT 01–03 retain their original ribs.

## FIT 04 print observation

The in-progress print photo shows loose strands under the upper collar.
For the next revision, consider a flange-down 45° taper under that collar
(2.245 mm radial projection). Preserve the tab retaining faces and check
that the added material leaves room for the bucket to seat.

The completed green FIT 04 coupon installed in the bucket (local photos
14846–14850). The owner reports that the hose enters and stops. Keep this
geometry as the baseline. The coupon omits the front 18.07 mm of the socket
and latch, leaving 8.95 mm before the bore taper. Actual hose contact point,
retention under pull, rotational play and sealing remain unverified.

FIT 04 follow-up: no discernible rotation or wobble. Installation was
easier than stock and pull-out resistance felt low, possibly lower than
stock. PLA with Lightning infill was reported. The cause is unresolved.

FIT 05 required considerable insertion force and failed to latch. Printed
ID roughly 57.40 mm by calipers, uncertain. The 0.30 mm shortfall is a
single observation. FIT 06 trials 58.10 mm without changing the stock ID.

FIT 07 and both full concepts use the corrected 33.84 mm socket depth
from the front face. FIT 01–06 retain the earlier 27.02 mm dimension.

The 58.10 mm trial diameter was reported usable, slightly tighter than stock.
Photo 14859 shows a transverse detail under the original latch bridge.
FIT 07 has a rounded entrance and a flat underside. Confirm the profile and whether the 5.88 mm
opening was measured at the narrowest point before modifying clearance.

Photos 14860–14861 show a spring arm on the hose with a sloped hook nose,
a steep trailing face and a small peg on the barrel beneath the arm.
Photos 14862 and 14864 show the open back of the socket bridge. Check the
latched assembly from this angle to locate the trailing face relative to
the rear edge and the transverse detail. Peg contact remains unverified.

Latched stock assembly (14865–14868): in 14868 the hook has sprung out
past the bridge and its nose nearly reaches the bucket flange. The rear
bridge edge appears to retain the hook on withdrawal. Contact with the
underside ridge is unclear. The nominal full model leaves 18.07 − 8.25 =
9.82 mm axially between the bridge and flange before any print tapers.
Check hook clearance again with the flange present.

FIT 07 stock latch section (cad.latch_profile): orange 6.48 mm at the
crown, blue 8.18 mm at the catch, both from the mouth face. Purple
2.24 mm measures the rim above the crown only. The front photo suggests the 4.80 mm top thickness and
29.94 mm outside width include the flange. With an estimated 0.90 mm
entry drop the rear face rises 3.46 mm (4.80 + 0.90 − 2.24), giving
a 26.2° slope from vertical. The 3 mm outer root rounds are estimated.

FIT 07 uses one rear plane across the bridge and both supports. The
6.48 mm depth refers to the intersection with the crown before rounding.

The printed FIT 07 coupon looked good and the hose latch appeared to work.
The combined bucket and latch assembly still needs a fit test.

Full prototypes follow photos 14876–14879. The estimated profile starts
6 mm below center, runs straight for 6 mm, then curves toward the outlet.
A 74° bend around an axis 7 mm below center continues into a straight
tangent tip. Photo 14880 inspired estimated 0.8 mm rounds on both edges of the scoop lip. Overall CAD length is 110.66 mm. Verify filter and bag clearance.
