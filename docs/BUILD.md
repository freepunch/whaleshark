# WhaleShark build guide

This is the full build, from printing to first flight. Every length is in millimetres. Positions are measured from the **wing leading edge (LE)**, not the nose, because the nose length is a parameter in the CAD and may differ between versions.

> **Status:** WhaleShark has not flown yet. The first layout passed XFLR5 stability analysis and the built geometry has a desk estimate of its neutral point (see [DESIGN.md](DESIGN.md#neutral-point-as-built-december-2026)), but the first airframe balanced tail-heavy in plain PLA. Read [Balance](#6-balance) before you print.

## 0. What you need

- Parts: [`bom/BOM.csv`](../bom/BOM.csv). Roughly $390 for the airframe and electronics, plus video and a radio if you don't own them.
- Printer: any bed of at least 220 x 220 mm that can print LW-PLA and PETG.
- Tools: soldering iron (temperature controlled, 350 to 400 C), hex drivers, hobby knife, 220 and 400 grit sandpaper, a hacksaw or rotary tool with a cut-off wheel for carbon, a dust mask for cutting carbon.
- Software: INAV Configurator 9.1.x, ExpressLRS Configurator, DJI Assistant or the goggles for O4 setup.

## 1. Print the parts

| Part | Material | Walls | Infill | Orientation |
|---|---|---|---|---|
| Wing sections (8, four per side) | LW-PLA | 2 perimeters | 0 to 5% gyroid | Standing on the root face |
| Ailerons (2) | LW-PLA | 2 | 0 to 5% | Standing on the root end |
| V-tail panels and ruddervators | LW-PLA | 2 | 0 to 5% | Standing on the root end |
| Pod shells | PETG, or PLA (the first airframe uses PLA) | 3 | 8 to 12% gyroid | Upright |
| Pod hatches (front bay, middle bay with GPS cradle) | LW-PLA or PETG | 2 | 5% gyroid | Outer skin up, resting on the edges (the GPS cradle walls sit flush with them) |
| Pod rear shell (carries the motor) | PETG, even with a PLA pod (motor heat softens PLA) | 4 | 25% or more | Upright |

- Check which kind of LW-PLA you have. Active-foaming brands (colorFabb, Bambu PLA Aero) foam in the nozzle and need high temperature and low flow, set by test cubes. Pre-foamed brands (Inland) print like ordinary PLA at normal flow and about 210 °C. Ready-made Bambu Studio presets for Inland LW-PLA are in `print/bambu/`.
- The wire channels inside the wings have peaked roofs so they print without support. Do not add supports inside them.
- Print one hinge test piece before the full wing set and adjust the clearance to your printer.
- There is no separate motor mount or boom fitting to print. The motor bolts to the rear face of `pod2_Rear` (four holes on a 31 mm square, 44 mm diagonal, around a 20 mm centre bore). The boom sockets are built into the wing and tail: a 95 mm deep 10 mm nacelle at the trailing edge of each `Wing*_Base` section, with holes for two M3 cross bolts, and a 28 mm deep 10 mm socket in the root of each `tail2_*Main` panel. The sockets are modelled at exactly 10.0 mm, so test-fit a boom and ream lightly if it is too tight.
- Weigh every part as it comes off the printer and log it. The tail parts matter most: each gram at the tail needs about 2.5 grams of extra nose weight to balance.

### Weight log (reference build)

Measured on a kitchen scale as each part comes off the printer. Printed on a Bambu with the presets in `print/bambu/`.

| Part | Material | Weight | Same part in plain PLA | Saving |
|---|---|---|---|---|
| WingL_Tip | Inland LW-PLA (pre-foamed) | 21 g | 31 g | 10 g, 32% |
| Outer wing panel, each (Middle 1 + Middle 2 + Tip) | Inland LW-PLA (pre-foamed) | 176 g | not printed | |

Pre-foamed LW-PLA came out about a third lighter than plain PLA, not the half the label suggests. Expect a similar ratio on the other LW-PLA parts.

## 2. Wing

1. Cut the spar from 10 x 8 mm carbon tube to 1120 mm. It runs through the holes in both pod side walls and ends in the wing tips: the bore runs 523 mm into each wing from its root face, and the root faces sit 40.9 mm either side of the centreline, so the longest spar that fits is about 1127 mm. The spar is never glued; it slides out for storage, and the tips trap it in flight.
2. The wing comes apart at the Base / Middle 1 joint for storage and transport. Each Base stays on the pod (it carries a boom); Middle 1, Middle 2 and the Tip form a removable outer panel that plugs into the Base with the 15 mm airfoil-shaped tongue on Middle 1 (the tongue also stops the panel rotating on the spar).
3. Dry-fit everything on the spar before any glue. Check the sections sit flush with no twist; sight down the trailing edge.
4. Glue each outer panel together (Tip to Middle 2 to Middle 1) with CA on the joint faces, on the spar for alignment but with no glue on the spar or in the spar bore. Slide it off once the CA has set.
5. Bond each Base to the pod side wall with epoxy, again with no glue on the spar.
6. Install the aileron servos in their pockets with the output arm aft. Run each lead through the wing channel to the root of Middle 1 and fit a servo plug there, so the lead unplugs from its extension in the Base when the panel comes off.
7. For flight, slide the outer panels onto the spar, push them fully into the Bases, plug in the aileron leads and run a strip of strong tape (strapping tape or Kapton) across the joint on the top and bottom surfaces. Check the panels cannot slide out before every flight.
8. Fit the ailerons (two printed pieces each, spanning Middle 1 and Middle 2, 237 to 544 mm from the centreline) and check they move freely through full travel without binding.

## 3. Booms and tail

1. Cut two 558 mm booms from 10 x 8 mm carbon tube (the strengthened nacelles take 95 mm of each boom).
2. Push each boom 95 mm into the nacelle at the trailing edge of the wing Base, 150 mm either side of centre (300 mm apart); the boom ends 612.5 mm behind the wing leading edge. Epoxy both at once with the pod, both Bases and the spar dry-assembled and the tail dry-fitted on the boom ends as an alignment jig, checking they are parallel and level from the front and from above. After the epoxy cures, drill and fit the two M3 cross bolts in each nacelle, 75 and 132.5 mm behind the wing LE.
3. Slide the tail panels onto the boom ends; each main panel has a 28 mm deep socket in its root. The V-tail is inverted: the panels rise 36.5 degrees above horizontal from the boom ends and meet at an apex 111 mm above the booms. Pointing the tail up keeps it out of the ground on landing.
4. Install a servo in each tail panel root, fit the ruddervators (40 mm chord, hinge 80 mm back from the panel LE) and connect the pushrods.
5. Run the ruddervator leads (with 500 mm extensions) forward along the booms and into the wing through the tail-lead channel branch.

Check: the tail leading edge should be 584.5 mm behind the wing leading edge, which gives a 578 mm tail arm from quarter chord to quarter chord.

## 4. Pod and electronics

The wiring diagram and soldering guide are linked from the project site. The summary:

| Device | Connects to | Power |
|---|---|---|
| Battery (XT60) | FC battery pads | 4S, 14.8 V nominal |
| ESC signal | S1 | Red wire removed |
| Aileron servos | S3, S4 | Vx rail (5 V) |
| Ruddervator servos | S5, S6 | Vx rail (5 V) |
| ELRS-R24-D | UART2 (CRSF) | 5 V |
| M10Q-5883 GPS | UART3, compass on I2C | 5 V |
| DJI O4 Air Unit Pro | UART1 (MSP DisplayPort) | 9 V pad (jumper set to 9 V) |

1. Solder the FC in this order: ESC pads, battery pads, receiver, GPS, O4. Clean flux and inspect each joint before the next.
2. Smoke-stop the first power-up: use a smoke stopper or a fused lead, no props, nothing else plugged in.
3. Mount the FC on soft standoffs as far forward as the pod allows.
4. Mount the GPS flush at the rear of the middle bay door, right above the back of the FC tray: with the door off and upside down, drop the module into the cradle on its underside with the ceramic patch facing up into the 15 x 15 mm window. Thread a zip tie in through one side slot, under the module, out through the other slot, around the bottom edge of the cradle wall and back to the head; pull snug. Arrow forward. The cable leaves through the 11 mm notch in the front wall of the cradle and drops straight down to the FC; leave enough slack to lift the door off. The GPS ends up about 270 mm from the O4 and about 100 mm from the motor; the first airframe leaves the compass off in INAV for that reason (fixed-wing navigation runs on GPS course).
5. O4 antennas: with the front hatch off, lay each antenna cable into the 2 mm channel that runs from the hatch opening down into the angled stub on that side of the nose, without unplugging the fragile U.FL connectors. Slide the antenna so its stem sits in the stub (4.2 mm bore), then clamp it with a small zip tie in the groove around the stub. Close the hatch.
6. Receiver antennas: feed one out through each 3.2 mm hole in the sides of the middle section (243 mm behind the nose datum, about 12 mm below the wing's lower surface). The holes sweep the antennas back at 30 degrees to the pod, under the wing. The position assumes antennas about 100 mm long, so the tips stay at least 25 mm ahead of the propeller; with longer antennas move the holes forward 0.87 mm for every extra millimetre. A dab of hot glue at each hole holds the angle.
7. Mount the motor on the PETG motor mount with M3 screws. Check the screws do not touch the windings.
8. The servos run on the Vx regulator, which needs battery power. They will not move on USB alone.

## 5. INAV setup

Flash INAV 9.1.x, target **MATEKF405SE**, with full chip erase. Then:

1. **Ports:** UART1 MSP DisplayPort, UART2 Serial RX, UART3 GPS.
2. **Configuration:** receiver type Serial, protocol CRSF. GPS on, protocol UBLOX, Galileo on. Compass off: it sits about 100 mm from the motor. For the DJI O4, OSD video system BFHDCOMPAT. Battery current scale 150.
3. **Board alignment and mixer:** tilt the airplane and check the 3D model in the Setup tab follows. If roll and pitch are backwards but yaw is right, the FC is turned around: set board yaw to 180. Then choose the airplane V-tail preset and match outputs to the table in section 4. If an axis is backwards in both Manual and Angle, flip the sign of that input on both of its servos. Do not use servo reverse on the V-tail: it flips pitch and yaw together.
4. **Calibrate** the accelerometer on a level surface, after setting the board alignment. If you use the compass, calibrate it outdoors away from metal.
5. **Bind** the receiver: same binding phrase in the radio and the receiver via ExpressLRS Configurator.
6. **Surface directions.** Check each one three times. Reversed controls cause more first-flight crashes than any design error.
   - Right roll stick: right aileron up, left aileron down.
   - Pull back on pitch: both ruddervators trailing edges up.
   - Right yaw: viewed from behind, both ruddervator trailing edges move to the right. On this inverted V (apex up) the right panel goes up and the left goes down, the opposite of a normal V-tail. Confirm by looking, not by reasoning.
   - In Angle mode, roll the airplane right by hand: the right aileron should go down to correct it.
7. **Failsafe:** Land for the first flights, guard time 1 s. With GPS and height working it circles down at about 75 m radius with the motor off. Without them it holds a gentle left spiral. Stay under 60 m, because INAV disarms after 20 seconds. Move the right stick to take over when the signal returns. Switch to RTH once GPS and navigation have flown. Check it by switching the radio off with the prop removed.
8. **Modes:** arm on its own switch on CH5, low for disarmed and high for armed, which ExpressLRS needs; Angle with Nav Launch, and Manual, on one three-position switch.
9. **Launch mode:** `nav_fw_launch_idle_thr` 1000 keeps the motor stopped in the hand, `nav_fw_launch_motor_delay` 500 lets the prop clear the hand, `nav_fw_launch_min_time` 500 stops a bumped stick from starting the motor early, `nav_fw_launch_climb_angle` 12. **Not 250 for the delay, as this guide said before December 29:** INAV counts from when it feels the throw, not the release. See [INAV_CHECK.md](INAV_CHECK.md). Bench test with the prop off: throttle up, and the motor stays stopped until a firm push.

Save a `diff all` from the CLI into `inav/` when your setup is working. The first airframe's bench diff is there as a reference, not to paste blind.

## 6. Balance

- **First flights: 42 to 50 mm behind the wing LE** (28 to 33% of the 150 mm chord). Aim for the middle, about 46 mm.
- **Forward limit: 30 mm.** Further forward is stable but leaves little elevator to flare.
- **Aft limit: 58 mm.** Never aft of 58 mm, and only move aft of 50 mm after the airplane has flown, in small steps with a dive test at each.
- These numbers come from a neutral point estimate of 65 to 73 mm behind the LE for the airplane as built. It is a desk estimate, not a flight result; the assumptions are listed in [DESIGN.md](DESIGN.md#neutral-point-as-built-december-2026). Earlier versions of this guide gave 30 to 35 mm, based on the first layout. That is still safe, just more nose-heavy than needed.
- Balance with everything installed, battery included, props on. Support it with fingertips under the wing at the mark; it should sit level or slightly nose-down.

If it is tail-heavy, fix it in this order:

1. Print the tail and outer wing sections in LW-PLA, not plain PLA.
2. Move electronics forward: FC, receiver and O4 into the nose.
3. Slide the battery as far forward as the bay allows. A heavier pack moved forward also helps.
4. Add ballast in the nose only for the last few millimetres.

The first prototype measured near 75% of chord (about 112 mm) in plain PLA. That is behind the neutral point, so it would have been unstable. Balancing at 46 mm instead of the old 32 mm needs roughly 60 g less nose weight at 1.2 kg, but the tail-heavy problem does not go away.

## 7. Before the first flight

- [ ] CG between 42 and 50 mm behind the LE
- [ ] All surfaces move the right way in Manual and in Angle mode
- [ ] Throws: roughly 10 mm up and down on ailerons and ruddervators, measured at the trailing edge, to start
- [ ] Prop is the EP pusher, spins the right way, nut tight
- [ ] Prop balanced on a balancer; motor bell spins without wobble
- [ ] No free play at any control surface when wiggled at the trailing edge
- [ ] Throttle sweep with the airplane strapped down: no buzz, blur or gyro spike at any steady throttle on the [test stand](TEST_STAND.md) (see [RESONANCE.md](RESONANCE.md))
- [ ] Failsafe tested with props off
- [ ] Battery strapped so it cannot slide aft
- [ ] Airspace checked; aircraft registered, number on the outside, Remote ID module charged and on
- [ ] Outer wing panels pushed fully home, aileron leads plugged in, joints taped top and bottom
- [ ] GPS has a fix and home is set before arming
- [ ] Range check passed
- [ ] Battery fully charged, 16.8 V
- [ ] Wing and booms do not flex or twist when you twist the airplane gently by the tail

Launch: hand launch in Angle with Nav Launch on, so the motor stays stopped until the airplane has left the hand. Set that switch before arming, and check the goggles say AUTOLAUNCH before the throttle goes up. Stand still and throw hard and level into a steady wind, hands ahead of the wing. In simulation at 1.45 kg in calm air, 12 of 100 throws at 10 m/s flew away and 94 of 100 at 12 m/s. A 3 m/s headwind takes the 10 m/s throw to about 90. Measure the throw with a dummy of the same weight first. Climb straight ahead, trim, then turn. Land motor-off to protect the prop.

## Open items

- Confirm the neutral point in flight (dive test, glide trim) or with a full XFLR5 rerun on the built geometry. The current figure is a vortex-lattice estimate from `scripts/stability/neutral_point.py`.
- Record the wing and tail incidences so trim can be computed.
- Flight-tested throws, rates and PIDs.
- Measured flight time and all-up weight.
