# Build status

Snapshot of the first airframe. The live day-to-day tracker is the Notion finish plan; update this file when something significant changes.

**As of 2026-12-19.** Goal: maiden flight before Christmas. Window now Dec 23 (Dec 22 tests), Dec 24 buffer.

## Done

- Electronics wired: FC, receiver, GPS, O4 Air Unit Pro (linked to Goggles 3, activated), ESC on S1 (calibrated, motor spins the correct pusher direction).
- Radio bound (binding phrase), switches mapped (CH5 arm, CH6 three-position: ANGLE / default / MANUAL), INAV V-tail mixer loaded.
- Printed: both wing tips, both Middle 2, both Middle 1, WingL_Base, pod (first version). Outer panels weigh 176 g each.
- Carbon tubes, props (4x APC 9x6EP) and balancer ordered/received as noted in Notion.

## In progress / next

- WingR_Base reprint (Dec 19), then tail mains, tail tops, then pod2 Front and MiddleBay door reprints.
- Wing assembly: CA outer panels, epoxy Bases to the pod, booms into nacelles, cross bolts.
- Arming from the radio, failsafe test, `diff all` saved to `inav/`.
- Measure the GPS module (footprint and height) before printing the MiddleBay door; measure receiver antenna length before drilling or printing the Middle side holes.
- Save pod2, WingL and WingR in Fusion; export `.f3d` sources to `cad/`.

## Open issues

- **S3 servo output not commanding** (power present). Swap test, INAV output mapping, reflow the S3 signal pin.
- **CG target disagreement.** `README.md`, `docs/BUILD.md` and `docs/DESIGN.md` say 42 to 50 mm behind the LE for first flights; the Notion plan says 37.5 mm with 30 to 35 mm for first flights. Resolve from `docs/DESIGN.md` (the neutral point analysis) before the balance check.
- **Weight.** Likely 1.35 to 1.5 kg all-up against a 1.2 kg target (estimate: outer panels measured, the rest typical). Weigh the pod, one Base and the tail. The static thrust test sets the real limit: thrust / 0.7.
- **Compass near the motor.** If it misbehaves with the motor running, disable it in INAV.

## Tests before the maiden

1. Tap test and slow-motion video (`docs/RESONANCE.md`).
2. Balance the props, throttle sweep on the test stand.
3. Static thrust on the test stand (`docs/TEST_STAND.md`).
4. Throws, directions, CG, range check, failsafe, preflight checklist.
