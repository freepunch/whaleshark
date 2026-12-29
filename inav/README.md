# INAV configuration

Target MATEKF405SE, INAV 9.1.0. The setup steps are in `docs/BUILD.md`, section 5.

| File | What it is |
|---|---|
| `whaleshark_diff_2026-12-21_bench.txt` | `diff all` after the bench checks on Dec 21, before the first flight. Board alignment yaw 180 (FC mounted turned around in the pod), compass off, V-tail and aileron directions verified in MANUAL and ANGLE, NAV LAUNCH (motor delay 250 ms, climb 12 degrees), failsafe Land with 1 s guard time, OSD set to BFHDCOMPAT for the DJI O4, battery capacity 2200 mAh (warning 660, critical 440). Modes: ARM on CH5, ANGLE + NAV LAUNCH on CH7 middle, MANUAL on CH7 high. Not flight-tested. **Three settings in it need changing before it flies:** see `docs/INAV_CHECK.md`. |

Use these as a reference, not something to paste blind. Your board orientation, servo directions and switch layout will differ: check every surface direction in MANUAL and ANGLE, and the 3D model in the Setup tab, after loading any diff. A flight-tested diff will be added after the maiden.
