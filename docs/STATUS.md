# Build status

Snapshot of the first airframe. The live day-to-day tracker is the Notion finish plan; update this file when something significant changes.

**As of 2026-12-20.** Maiden moved off the rain days. Window A: Sat Dec 26, only if every pre-maiden check passes. Window B: early January (about Jan 2 to 15), picking the calmest day. Dec 23 and 24 (forecast heavy rain) are build and test days.

## Done

- Electronics wired: FC, receiver, GPS, O4 Air Unit Pro (linked to Goggles 3, activated), ESC on S1 (calibrated, motor spins the correct pusher direction).
- Radio bound (binding phrase), switches mapped (CH5 arm, CH6 three-position: ANGLE / default / MANUAL), INAV V-tail mixer loaded.
- Printed (all flight parts, as of Dec 24): wing tips, Middle 1 and 2, both Bases, both ailerons, pod2 (PLA shells, PETG Rear motor mount), tail mains, tops and both ruddervators. Outer panels weigh 176 g each.
- S3 servo output fixed (Dec 19). Spar (1120 mm) and booms (558 mm) cut and scuffed.
- Carbon tubes, props (4x APC 9x6EP) and balancer received. One prop balanced; 6 mm adapter ring reamed to fit the shaft.
- FAA registration done Dec 24 (Part 107, broadcast module Ruko R111S), valid to Dec 2029.
- Bungee launch designed and simulated (hook pad STL in `stl/launch/`, sim in `scripts/launch/`). Not for the maiden.

## In progress / next

- Optional: spare aileron and ruddervator before the maiden.
- Wing assembly: CA outer panels, epoxy Bases to the pod, booms into nacelles, cross bolts.
- INAV bench: arm from the radio, disable the compass, NAV LAUNCH for the hand launch (idle throttle 1000, short motor delay, climb 10 to 12 degrees), ELRS failsafe to no pulses, `diff all` saved to `inav/`.
- Glue the S4 to S5 servo power jumper and header after a wiggle test under power.
- Remote ID: R111S broadcast verified Dec 24 (the Ruko app would not accept the FAA number as the operator number; not needed for US broadcast). Mark the registration number on the airframe, mount the module on top of the pod.
- Measure the GPS module (footprint and height) before printing the MiddleBay door; measure receiver antenna length before drilling or printing the Middle side holes.
- Save pod2, WingL and WingR in Fusion; export `.f3d` sources to `cad/`.

## Open issues

- **Weight.** Likely 1.35 to 1.5 kg all-up against a 1.2 kg target (estimate: outer panels measured, the rest typical). Weigh the pod, one Base and the tail. The static thrust test sets the real limit: thrust / 0.7.
- **Compass near the motor.** Disable it in INAV for the maiden; fixed-wing navigation runs on GPS course.
- **Hand launch margin.** Stall about 39 km/h at 1.45 kg. In the launch simulation an 8 m/s throw reaches the ground and a 10 m/s throw flies. Use NAV LAUNCH and the strongest thrower.

## Tests before the maiden

1. Tap test and slow-motion video (`docs/RESONANCE.md`).
2. Balance the props, throttle sweep on the test stand.
3. Static thrust on the test stand (`docs/TEST_STAND.md`).
4. Throws, directions, CG, range check, failsafe, preflight checklist.
