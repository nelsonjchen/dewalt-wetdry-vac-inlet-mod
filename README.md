# DeWalt Wet/Dry Vac Downward Inlet for Dust Bags

On the vacuum used for this project, the hose enters near the center of
the collection bag, but the stock scoop sends hair toward one end. This
replacement aims the scoop down to test whether more of the bag gets used.

## Choose an outlet

| FIT 08D · Downward | FIT 08S · Sideways |
| --- | --- |
| <img src="docs/downward.png" alt="Downward scoop seen from below the bag opening" width="360"> | <img src="docs/sideways.png" alt="Sideways scoop from the same angle" width="360"> |
| [Print STL](models/full-downward.stl) · [Edit STEP](models/full-downward.step) | [Print STL](models/full-sideways.stl) · [Edit STEP](models/full-sideways.step) |

Both designs use the same hose socket and bucket mount. With the latch up,
FIT 08D points toward the bottom of the drum. FIT 08S follows the original
sideways direction for comparison.

## Print and fit

<img src="docs/socket.png" alt="Hose socket, latch and tapered retention rings on FIT 08D" width="420">


The complete assembly, bag clearance and effect on hair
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
uv run --locked -m cad.preview
uv run --locked ocp-viewer --host 127.0.0.1 --port 3941
```

Run `uv run --locked -m cad.full --view` in another terminal to compare
both models in [OCP Viewer](http://127.0.0.1:3941/viewer).
See [measurements](docs/measurements.md) and [CAD parameters](cad/inlet.py).
Numbered reference photos are local design notes and are omitted from the repository.

## License

Nelson Chen licenses the original CAD, source code, model exports, renders
and documentation under [CC BY-SA 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/).
See the [full license](LICENSE).

When sharing a remix, credit the original, link to the license, describe
your changes and share the adaptation under the same license.

Suggested credit

> [DeWalt Wet/Dry Vac Downward Inlet for Dust Bags](https://github.com/nelsonjchen/dewalt-wetdry-vac-inlet-mod)
> by Nelson Chen (nelsonjchen), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
