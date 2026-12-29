<p align="center"><img src="brand/digital/readme-banner.png" alt="WhaleShark logo and wordmark beside a render of the airframe"></p>

# WhaleShark

An open-source, 3D-printed twin-boom pusher FPV airplane. 1191 mm span, E395 wing, inverted V-tail, 4S power, INAV on a Matek F405-WING-V2. Named for being big and fairly slow.

**Status: not yet flown.** The design is complete and the first airframe is in final assembly, with the maiden planned for January 9 to 15, 2027. Expect changes after the first flights.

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
| `CLAUDE.md` | Project context for AI-assisted sessions: rules, key numbers, coordinates, workflows |
| `docs/DECISIONS.md` | Dated log of design decisions and the reasons for them |
| `docs/STATUS.md` | Snapshot of the first airframe's build state and open issues |
| `docs/BUILD.md` | The full build guide: printing, assembly, wiring, INAV, balance, first flight |
| `docs/DESIGN.md` | How the airplane was sized and why |
| `docs/RESONANCE.md` | Vibration and resonance estimates, risks, and the tap test and throttle sweep to run before flying |
| `docs/TEST_STAND.md` | Bench hold-down for prop-on ground tests: goBILDA U-channel frame, build steps, safety, test procedures |
| `docs/BUNGEE.md` | Bungee launch (designed and simulated, not flown): tubing sizing, tow hook pad, INAV launch settings, simulation results |
| `stand/` | Source scripts for the goBILDA test stand saddle and drawings |
| `bom/BOM.csv` | Parts list with specific parts, quantities and approximate prices |
| `stl/` | Printable parts |
| `cad/` | Fusion 360 source files |
| `airfoils/` | E395 and NACA 0012 coordinates, Selig format, for XFLR5 or CAD |
| `scripts/fusion/` | Fusion 360 scripts that generate the wing and tail sections |
| `scripts/stability/` | Neutral point estimate for the built geometry (Python, numpy) |
| `inav/` | INAV configuration |
| `site/` | The project website: build guide, wiring, soldering, flight log and AirAware pages |

## License

[CC BY-SA 4.0](LICENSE). You can build, modify and sell WhaleShark or derivatives, as long as you credit Noah Campbell and share your changes under the same license.

## Safety

Fly under the rules where you live. In the US that means FAA Part 107 or the recreational exception, with TRUST certificate and Remote ID where required. Always bench-test with the prop removed.

## Project site

Live at https://whalesharkuav.com, deployed on Vercel from `site/` on `main`. The pages are plain HTML with no build step, so you can also open `site/index.html` directly in a browser.

The flight log page (`site/flightlog.html`) keeps entries in your browser only. Export a CSV after each session if you want to keep or share them.
