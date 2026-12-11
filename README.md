# WhaleShark

An open-source, 3D-printed twin-boom pusher FPV airplane. 1191 mm span, E395 wing, inverted V-tail, 4S power, INAV on a Matek F405-WING-V2. Named for being big and fairly slow.

**Status: not yet flown.** The design is complete and the first airframe is being built. Expect changes after the first flights.

## Specs

| | |
|---|---|
| Wingspan | 1191 mm |
| Chord | 150 mm, constant |
| Airfoil | E395 wing, NACA 0012 tail |
| Tail | Inverted V, 36.5 degrees, 578 mm tail arm |
| Target weight | 1.2 kg |
| CG | 42 to 50 mm behind wing leading edge for first flights (28 to 33% chord) |
| Power | 2814 1400KV, APC 9x6EP, 4S 2200 mAh |
| Flight controller | Matek F405-WING-V2, INAV 9.1 |
| Estimated flight time | 10 to 12 minutes, mixed flying (not yet measured) |

## Repository

| Folder | Contents |
|---|---|
| `docs/BUILD.md` | The full build guide: printing, assembly, wiring, INAV, balance, first flight |
| `docs/DESIGN.md` | How the airplane was sized and why |
| `bom/BOM.csv` | Parts list with specific parts, quantities and approximate prices |
| `stl/` | Printable parts |
| `cad/` | Fusion 360 source files |
| `airfoils/` | E395 and NACA 0012 coordinates, Selig format, for XFLR5 or CAD |
| `scripts/fusion/` | Fusion 360 scripts that generate the wing and tail sections |
| `scripts/stability/` | Neutral point estimate for the built geometry (Python, numpy) |
| `inav/` | INAV configuration |
| `site/` | The project website, one self-contained HTML page |

## License

[CC BY-SA 4.0](LICENSE). You can build, modify and sell WhaleShark or derivatives, as long as you credit Noah Campbell and share your changes under the same license.

## Safety

Fly under the rules where you live. In the US that means FAA Part 107 or the recreational exception, with TRUST certificate and Remote ID where required. Always bench-test with the prop removed.

## Project site

The documentation site is one self-contained page, `site/index.html`. Open it in any browser; it needs no build step.
