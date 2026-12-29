# Build status

Snapshot of the first airframe. The live day-to-day tracker is the Notion finish plan; update this file when something significant changes.

**As of 2026-12-25.** Window A (Dec 26) skipped: airframe not finished. Maiden window Jan 9 to 15, calmest day. Day-by-day plan in the Notion finish plan.

## Done

- Electronics wired: FC, receiver, GPS, O4 Air Unit Pro (linked to Goggles 3, activated), ESC on S1 (calibrated, motor spins the correct pusher direction). Installed in the pod Dec 22.
- Radio bound (binding phrase). Switches: CH5 arm, CH7 three-position (MANUAL high, ANGLE + NAV LAUNCH middle).
- INAV bench finished Dec 21: board yaw 180, compass off, V-tail mixer with pitch, roll and yaw signs flipped, all directions checked in MANUAL and ANGLE, launch mode, Land failsafe tested, `diff all` saved in `inav/`.
- Printed (all flight parts, as of Dec 24): wing tips, Middle 1 and 2, both Bases, both ailerons, pod2 (PLA shells, PETG Rear motor mount), tail mains, tops and both ruddervators. Outer panels weigh 176 g each.
- S3 servo output fixed (Dec 19). Spar (1120 mm) and booms (558 mm) cut and scuffed.
- Outer panels glued, ailerons and servos fitted. Pod assembled, Bases bonded on, booms epoxied into the nacelles (Dec 22). Tail leads resized, soldered and tested (Dec 25).
- Carbon tubes, props (4x APC 9x6EP) and balancer received. One prop balanced; 6 mm adapter ring reamed to fit the shaft.
- FAA registration done Dec 24 (Part 107, broadcast module Ruko R111S), valid to Dec 2029. Remote ID broadcast verified Dec 24.
- Bungee launch designed and simulated (hook pad STL in `stl/launch/`, sim in `scripts/launch/`). Not for the maiden.

## In progress / next

- **First: clear CA from the spar bore.** The wing cannot go together until the 1120 mm spar slides in. Do not cut the spar.
- Route the right aileron extension. It stops 100 to 117 mm from the root face, where the floor steps into the tail-lead channel.
- Confirm the PETG motor mount (epoxy, not CA), Base fillets and booms are done and cured.
- M3 cross bolts at 75 and 132.5 mm if not already in, then the tail mount check. Tie the tail leads to the booms.
- Glue the S4 to S5 servo power jumper. Balance the other three props.
- Mark the registration number on the outside. Mount the R111S on top of the pod, 10 cm or more from the receiver antennas.
- Weigh the pod, one Base, the tail and the whole airplane, then balance it.
- Build the goBILDA test stand.
- After the maiden, optional: reprint the pod2 Front and MiddleBay door. Measure the GPS module and the receiver antennas first.
- Save pod2, WingL and WingR in Fusion; refresh the `.f3d` in `cad/`.

## Open issues

- **Weight.** Likely 1.35 to 1.5 kg all-up against a 1.2 kg target (estimate: outer panels measured, the rest typical). Weigh the pod, one Base and the tail. The static thrust test sets the real limit: thrust / 0.7.
- **Hand launch margin.** Stall about 39 km/h at 1.45 kg. A 10 m/s throw flew as a single perfect throw. With throw errors, gusts and the motor starting 0.25 s after release, 12 of 100 fly at 10 m/s in calm air, 59 at 11 m/s and 94 at 12 m/s (simulated). A steady 3 m/s headwind takes 10 m/s to about 90. In the same model the bungee at 70 N flies 99 of 100 in calm air, so weigh it against the hand launch once the throw has been measured with a dummy.
- **INAV settings to change before the maiden.** Motor delay 250 to 500 ms, launch minimum time 500 ms, and the arm switch reversed so CH5 is high when armed. Reasons in [INAV_CHECK.md](INAV_CHECK.md).

## Tests before the maiden

1. Tap test and slow-motion video (`docs/RESONANCE.md`).
2. Balance the props, throttle sweep on the test stand.
3. Static thrust on the test stand (`docs/TEST_STAND.md`).
4. Throws, directions and CG again on the finished airframe, range check, failsafe repeat, preflight checklist.
