# Bungee launch

Designed and simulated in December 2026. Not built or flown yet: every number here is a desk estimate.

## Summary

A short bungee launch works for WhaleShark in simulation: two 4 m legs of 3/16 in latex tubing on a 15 m line, pulled to 70 N, release it at about 20 m/s (1.8 times stall) 0.57 s after the helper lets go, with the CG never below 1.6 m at the design point.

- **Hook:** an M4 set screw raked 45 degrees aft, in a 9.6 g PETG pad bonded and bolted under the pod2 Front, 125 mm ahead of the wing LE. No reprint; the screw comes out for normal flights. STL in `stl/launch/pod2_TowHookPad.stl`.
- **Launch:** INAV NAV LAUNCH, motor stopped until 0.5 s after release, climb angle 10 degrees, a gentle forward-and-up push from the helper.
- **Margins:** holds across 1.35 to 1.55 kg, CG 42 to 50 mm, ±30% tubing stiffness (when the pull is measured) and headwind. Peak hook load 70 N; the pad gets a 105 N proof pull before first use.
- **What it depends on:** measuring the pull with a scale, the push, launching into the wind and using launch mode. With no push the airplane dips to 0.63 m; in MANUAL with the elevator at cruise trim it sinks into the ground.
- **Not for the maiden.** Hand-launch the maiden with INAV launch mode; fit the pad after, then make the first bungee launch light, on a calm day, on video.

Everything here is a desk estimate, not a flight result. The table at the end lists what is measured and what is not.

## Launch method

WhaleShark launches on a short bungee: latex tubing staked upwind, a line to a hook under the pod nose, released by hand with the motor stopped. The tubing pulls the airplane to about 20 m/s in 0.6 s, the ring drops off the hook when the tubing goes slack about 8 m out, and the motor starts 0.5 s after release.

| Method | How it works | Fit for WhaleShark |
|---|---|---|
| Hand throw | Helper runs and throws | The prop passes the hand as the airplane leaves it; speed depends on the thrower |
| Short hi-start (chosen) | Stretched tubing on a stake pulls the airplane along a line; ring drops off a rear-facing hook when the line goes slack | No hand near a spinning prop, same speed every launch, about $40 in parts, only new part is a hook pad |
| Bungee catapult from the ground or a ramp | Short bungee pulls the airplane along the ground or a rail | The 9 in prop tip sits 84 mm below the belly line (motor axis at y = 29.5 mm, prop radius 114 mm), so the airplane needs a raised cradle or sled; a separate build |
| Rail catapult with sled | Sled on a rail, airplane released at the end | Most repeatable, most work; worth it only for routine flying at high weight |

The pusher layout suits a hi-start. The hook is under the nose half of the pod, so the line always runs forward and down from the airplane, away from the prop. When the ring drops, it falls forward and below the airplane.

## Requirements

The launch has to put WhaleShark above 1.5 times stall speed with no hand near a spinning prop, at any weight from 1.35 to 1.55 kg.

| Requirement | Target | Basis |
|---|---|---|
| Speed when the ring drops | At least 1.5 x stall: 16.3 m/s at 1.45 kg | Stall about 10.9 m/s (39 km/h) at 1.45 kg with CLmax 1.1, estimated |
| Lowest CG height | At least 1.0 m | The prop tip sits about 0.13 m below the CG |
| Time above stall angle once above stall speed | Under 0.3 s | A short spike is unavoidable while accelerating from the hands |
| Hook and pad | Survive a proof pull of 1.5 x the launch pull (105 N) | Pull set to 70 N |
| Motor | Stopped until the airplane has left the hands | Pusher prop passes the helper’s hands |
| Line and ring | Always ahead of and below the prop | Pusher layout |
| Pod | No reprint; hook removable for normal flying | pod2 Front stays as printed; belly landings |
| Field | About 30 m of layout | Park-sized fields |

## Bungee sizing

Two 4 m legs of 3/16 in ID latex tubing (one 8 m length folded in half) on a 15 m line, stretched until a luggage scale reads 70 N, release the airplane at about 20 m/s after 0.57 s and 8 m.

| Item | Value |
|---|---|
| Tubing | 3/16 in ID x 1/16 in wall (5/16 in OD) latex surgical tubing, 8 m folded: two 4 m legs, 63 mm² of rubber |
| Line | 15 m braided line, 100 lb test (445 N, over 4 times even a 96 N pull) |
| Pull at the launch mark | 70 N: 7.1 kg or 15.7 lb on a luggage scale, set every session |
| Stretch at 70 N | About 2.9 x, estimated; the scale reading is what counts |
| Stake to launch mark | About 27 m |
| Stored energy | About 300 J |
| Release at the design point | 19.7 m/s (1.8 x stall), 1.7 m up, 0.57 s after letting go |

Pull force decides how quickly the airplane gets through stall speed. Until about 11 m/s the wing cannot hold the airplane up, so it sinks while the tubing accelerates it. One strand (37 N) let it sink to the ground in most of the early runs. Two strands at 70 N keep it above 1.6 m. Three strands (110 N) would be more than a helper can hold.

Tubing length decides energy, and energy decides release speed. Four meter legs give about 20 m/s, which is enough margin without pushing the PLA control surfaces past cruise speed.

Set the pull with a scale, not by stretching to a length. Latex varies batch to batch and with temperature. If the tubing is 30% stiffer than assumed, a blind 3 x stretch pulls 95 N. Pulling to 70 N on the scale keeps release speed between 16.6 and 24.6 m/s across that range.

## Tow hook and pad

The hook is an M4 x 20 set screw, raked 45 degrees aft, in a 9.6 g PETG pad bonded under the pod2 Front, 125 mm ahead of the wing LE (170 mm ahead of a 45 mm CG). The pod needs no reprint, and the set screw unscrews for normal flying.

**Why that far forward.** The hook sits about 48 mm below the CG, so the line pull pitches the nose up. For the first 0.2 s the airplane is too slow for the elevator to resist. A hook near the CG pitched the airplane up past 35 degrees and stalled it into the ground. At 170 mm ahead the pitch peaks at 14 degrees, and 40 mm further aft it reaches 18. This is how tow planes rig their hooks: far forward, so the airplane lines up with the line.

**How the ring lets go.** The ring slides off the pin when the tubing goes slack and the airplane outruns the line, about 8 m from the launch mark. It also slides off if the line ever gets more than about 59 degrees below the pod axis (45 degree pin plus friction). In every simulated case the line stays within 24 degrees, so the ring cannot drop early. A wild pitch-up would release it, which is the safe failure.

**The pad.** Its top face is sampled from the belly surface in `pod2_Front.stl`, so it seats flush. It spans 92 to 157 mm ahead of the wing LE on the centreline, is 30 mm wide and 5 mm deep, and has a 13 mm boss around the pin. Ramped ends let it act as a skid on belly landings. A hex channel holds the M4 nut and is closed off by the belly once bonded. Two countersunk M3 holes, 106 and 142 mm ahead of the LE, take through-bolts with fender washers inside, under the battery tray, where there is about 10 mm of room between the skin and the tray.

![Tow hook pad on the pod2 Front belly: centreline section and view from below](img/TowHookPad.png)

| Part | Load at the 105 N proof pull | Result |
|---|---|---|
| M4 set screw, bending at the pin root | 0.42 N·m, 138 MPa at the thread root | Under the yield of steel set screws; use alloy (black) or stainless |
| Epoxy bond, about 1,800 mm² | 0.06 MPa shear | Far below what epoxy holds on scuffed PETG; the M3 bolts back it up |
| PETG behind the pin | About 4 MPa bearing | PETG yields near 50 MPa |
| Front to Middle joint | About 48 N tension at peak acceleration (4.7 g) | Fine if glued; check how yours is joined |
| Battery (about 230 g) | About 11 N pushing aft | Strap it so it cannot slide aft and shift the CG |
| Each outer wing panel (176 g) | About 8 N fore and aft | Carried by the spar and tongue; tape the joint as usual |

## Release and INAV setup

Launch in INAV NAV LAUNCH mode with the motor stopped until 0.5 s after release and a 10 degree climb angle. The helper holds the airplane at the 70 N mark and lets go with a gentle push forward and slightly up.

NAV LAUNCH is built for this: it [detects a thrown or bungee launch by acceleration](https://github-wiki-see.page/m/iNavFlight/inav/wiki/Auto-Launch-(NAV_LAUNCH)) and, being [based on Angle mode, holds wings level and a set climb angle](https://github.com/iNavFlight/inav/wiki/Auto-Launch-(NAV_LAUNCH)). Do not launch in MANUAL. With the elevator left at cruise trim and no stabilisation, the simulated airplane sank into the ground after release.

| INAV setting | Value | Why |
|---|---|---|
| NAV LAUNCH | On a switch, used with ANGLE | Launch detection plus pitch hold |
| `nav_fw_launch_idle_thr` | 1000 | Motor stopped while the helper holds the airplane |
| `nav_fw_launch_motor_delay` | 500 ms, the INAV 9.1 default. Hand launches use the same | The prop starts when the airplane is about 6 m past the helper |
| `nav_fw_launch_climb_angle` | 10 degrees for the first launches (default 18) | At 18 degrees the airplane spends 0.38 s above stall angle, against 0.23 s at 10 |
| `nav_fw_launch_thr` | About 1800, then set from the test stand | The simulation assumed 75% of static thrust |
| `nav_fw_launch_accel` | Default | The bungee gives about 4.7 g at release, well over the threshold |

Defaults are from the [INAV autolaunch guide](https://www.scribd.com/document/713848339/INAV-Autolaunch).

How the helper holds and releases:

1. One hand under the nose (battery bay), the other under the pod just ahead of the wing. Both hands stay ahead of the wing.
2. Hook at about 1.8 m (shoulder to head height), wings level, nose about 5 degrees up.
3. On the pilot’s call, push forward and slightly up as you let go, about 3 m/s, like a firm paper-airplane throw. Then step aside.

The push matters more than anything else the helper does. With no push, the airplane dips to 0.63 m before it flies (below the 1 m target, though still clear of the ground). A 5 m/s push keeps it at release height the whole way.

## Simulation and validation

In a pitch-plane simulation the design launches cleanly across the weights, CG positions and tubing stiffness tested: release at 15 to 25 m/s, and the CG never below 1.26 m as long as the helper pushes and INAV holds pitch.

![Simulated side view of the launch](img/bungee_launch_side_view.png)

*scripts/launch/histart_sim.py · simulated, not flown · 1.45 kg, CG 45 mm, still air*

The bungee gets the airplane through stall speed in about 0.2 s, so the dip after letting go is small. A hand throw depends entirely on the thrower: a perfect 10 m/s works, 8 m/s does not. With throw errors and gusts, only about 12 of 100 fly at 10 m/s in calm air, against 99 of 100 for the bungee at 70 N and about half at 55 N (simulated, 1.45 kg).

### What the model includes

- Forward, vertical and pitch motion, stepped every 1 ms (`scripts/launch/histart_sim.py`).
- Linear lift up to an estimated stall (CLmax 1.1, 9.6 degrees body angle), a drag polar, pitch stiffness from the static margin in DESIGN.md, damping and elevator power from the tail volume.
- Tubing modelled as rubber, including the mass of the moving tubing; the line force acts at the hook, so its pitching moment is included; the ring drops on slack or line angle.
- INAV launch mode as a pitch-angle hold limited to 20 degrees of elevator; motor start after the delay; thrust falling with airspeed.
- Energy check: in a test run, the energy that ended up in the airplane, drag and moving tubing matched the energy stored in the stretched tubing to within about 1%.

### Sensitivity

Each row changes one thing from the design point (1.45 kg, CG 45 mm, 70 N pull, 3 m/s push, 10 degree climb angle, still air).

| Case | Release speed (m/s) | Lowest CG height (m) | Above stall angle (s) | Peak hook load (N) | Height at 6 s (m) |
|---|---|---|---|---|---|
| Design point | 19.7 | 1.62 | 0.23 | 70 | 19.5 |
| Light, 1.35 kg | 20.3 | 1.69 | 0.20 | 70 | 20.9 |
| Heavy, 1.55 kg | 19.2 | 1.54 | 0.28 | 70 | 18.1 |
| Heavy, 1.55 kg, CLmax 1.0 | 19.2 | 1.40 | 0.36 | 70 | 17.8 |
| Stiffer tubing (+30%), pulled to 70 N | 16.6 | 1.58 | 0.25 | 71 | 17.2 |
| Softer tubing (-30%), pulled to 70 N | 24.6 | 1.66 | 0.22 | 70 | 22.8 |
| Stiffer tubing, stretched 3x without measuring | 23.5 | 1.75 | 0.14 | 96 | 22.5 |
| Pull 55 N (stretch short) | 15.1 | 1.33 | 0.36 | 55 | 15.8 |
| Let go with no push | 19.7 | 0.63 | 0.40 | 70 | 18.0 |
| Push 5 m/s | 20.0 | 1.80 | 0.13 | 70 | 20.3 |
| Nose 5 deg down at release | 19.6 | 1.50 | 0.25 | 70 | 19.2 |
| Nose 15 deg up at release | 19.8 | 1.69 | 0.21 | 70 | 19.7 |
| Released low, 1.4 m | 19.6 | 1.26 | 0.23 | 70 | 19.1 |
| Headwind 3 m/s | 22.5 | 1.80 | 0.12 | 70 | 22.0 |
| Headwind 6 m/s | 25.3 | 1.80 | 0.00 | 70 | 24.3 |
| Tailwind 2 m/s (wrong way) | 17.9 | 1.32 | 0.32 | 70 | 17.7 |
| CG forward (42 mm, margin 21%) | 19.7 | 1.62 | 0.21 | 70 | 19.3 |
| CG aft (50 mm, margin 10%) | 19.7 | 1.62 | 0.25 | 70 | 19.6 |
| Hook 40 mm further aft | 19.6 | 1.54 | 0.29 | 70 | 19.3 |
| Hook 6 mm lower | 19.7 | 1.58 | 0.26 | 70 | 19.4 |
| Pitch inertia -30% | 19.7 | 1.63 | 0.23 | 70 | 19.5 |
| Pitch inertia +30% | 19.7 | 1.61 | 0.24 | 70 | 19.5 |
| Weak motor (12 N static) | 19.7 | 1.62 | 0.23 | 70 | 17.4 |
| Motor does not start | 19.6 | 1.62 | 0.23 | 70 | 7.8 |
| Launch climb angle 18 deg (INAV default) | 19.4 | 1.56 | 0.38 | 70 | 29.9 |
| No stabilisation (manual, elevator neutral) | 19.9 | -0.59 | 0.22 | 70 | 0.9 |

The design point meets every target, and so do the changes in weight, CG, inertia, headwind and measured tubing stiffness. Five cases spend longer than 0.3 s above stall angle: heavy with a pessimistic CLmax, a 55 N pull, no push, a tailwind and INAV’s default 18 degree climb. Two cases go below the 1 m height target: no push (0.63 m) and an unstabilised launch, which crashes. Each of those is handled by the procedure: measure the pull, push, launch into the wind, use a 10 degree climb angle and launch mode.

## Parts and procedure

The whole kit costs roughly $40 to $60 (estimate) and the pad is a 9.6 g print; nothing on the airplane is reprinted.

| Part | Qty | Notes |
|---|---|---|
| Latex surgical tubing, 3/16 in ID x 1/16 in wall (5/16 in OD) | 8 m (25 ft is fine: 3.8 m legs) | Folded in half; store out of sun |
| Braided line, 100 lb test | 15 m | Kite line or braided Dacron |
| Steel ring, 20 to 25 mm, welded or a stiff split ring | 2 | One for the line end, one at the tubing fold |
| Small swivel | 1 | Between tubing and line, stops twist |
| Ground stake or screw-in tie-out stake | 1 | Must hold 100 N sideways |
| Digital luggage scale, 40 kg | 1 | Sets the 70 N pull |
| `pod2_TowHookPad.stl`, PETG | 1 | Print on its flat bottom face, 4 walls, 40% infill |
| M4 x 20 set screw (headless) and M4 nut | 1 each | A bolt head at the tip would trap the ring |
| M3 x 12 countersunk screws, nylon-insert nuts, fender washers | 2 each | Through-bolts under the battery tray |
| 30-minute epoxy |  | Bond the pad |

### Fit the pad

1. Press the M4 nut into the hex channel from the top (curved) face of the pad until it seats.
2. Mark the belly centreline. The pin exit sits 125 mm ahead of the wing LE; the pad runs from 92 to 157 mm ahead of it.
3. Scuff the belly and the pad’s top face with 120 grit and wipe with alcohol.
4. Hold the pad in place and drill the two M3 holes through the belly with the pad as a jig. Check inside first that the drill will not hit wires under the battery tray.
5. Epoxy the pad on, fit the M3 screws with fender washers and nuts inside, and tape it down. Let it cure fully.
6. Thread the M4 set screw in with a hex key until about 10 mm sticks out. Smooth the tip with a file so the ring slides off cleanly.
7. Proof test: with the airplane assembled and a helper holding it by the pod at the wing, pull the hook forward with the luggage scale to 10.7 kg (105 N) for 5 seconds. Check the pad, the Front to Middle joint and that the battery did not move.

### Set up the bungee

1. Stake both tubing ends together at the upwind end. The fold points toward the launch area, with a ring and the swivel there, then the 15 m line and the ring that goes on the hook.
2. Hook the luggage scale to the ring and walk back until it reads 7.1 kg (70 N). Mark that spot. It should be about 27 m from the stake. Repeat each session; latex changes with temperature and age.
3. Keep 60 m clear ahead and nobody standing beside the line.

### Launch

1. Preflight as usual, plus: battery strapped against sliding aft, set screw tight, CG checked, INAV launch settings above.
2. Pilot arms in ANGLE with NAV LAUNCH on and throttle at launch position; the motor stays stopped.
3. Helper hooks the ring on and holds the airplane at the mark (nose and pod just ahead of the wing, hook at about 1.8 m, wings level, nose about 5 degrees up).
4. On the pilot’s call, the helper pushes forward and slightly up while letting go, then steps aside.
5. The ring drops about 8 m out, the motor starts at 0.5 s and INAV climbs at 10 degrees. Take over once the airplane is well clear and climbing.
6. If the motor does not start: lower the nose and land straight ahead. The airplane leaves the line at about 20 m/s.
7. Never let go of a stretched line without the airplane on it: the ring flies back at the stake.
8. Remove the set screw for flights that do not use the bungee.

## Estimated vs measured

The geometry comes from the pod2 and wing STLs; almost everything else is an estimate, and the launch procedure is built so the important ones get measured at the field.

| Input | Value used | Status | How it gets measured |
|---|---|---|---|
| Bungee pull | 70 N | Set at the field | Luggage scale, every session |
| Tubing stiffness | Shear modulus 0.4 MPa, ±30% tested | Estimate | Irrelevant once the pull is set by scale; stretch length shows it |
| All-up weight | 1.45 kg, 1.35 to 1.55 tested | Estimate | Scale |
| CG | 45 mm, 42 to 50 tested | Target | Balance |
| CG height above the belly | About 38 to 40 mm (hook 48 mm below the CG) | Estimate | Hang test; 6 mm lower tested |
| Stall | CLmax 1.1, 1.0 tested | Estimate | First flights |
| Static thrust | 16 N full, 75% at launch throttle | Estimate | Test stand |
| Pitch inertia | 0.07 kg·m², ±30% tested | Estimate | Swing test, or leave it: it barely matters |
| Static margin | 15%, 10 to 21 tested | DESIGN.md estimate | Flight |
| Front to Middle joint | Assumed glued | Not checked | Look at yours |

What the model leaves out:

- Roll and yaw. The airplane spends about 0.2 s above stall angle while accelerating from the hands. A wing drop there cannot be predicted in a pitch-only model. Wings level at release and ANGLE mode’s roll hold are the mitigation.
- Crosswind, gusts, line sag and line drag.
- Ground effect, and any lift from the helper’s push beyond the speed it adds.
- The real INAV controller: launch mode was modelled as a simple pitch hold.

First launch plan: low weight, calm day or steady headwind, pull checked on the scale, a firm push, and an abort if the helper is unsure. Watch the first release on video and compare the ring drop point with the 8 m predicted.
