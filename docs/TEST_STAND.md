# Test stand

A bench hold-down for running WhaleShark with the prop on, before the first flight. It holds the airplane by the wing roots only, so the booms, tail and wingtips are free to vibrate the way they will in the air. It is used for three tests:

1. Tap test and slow-motion test (natural frequencies, see [RESONANCE.md](RESONANCE.md))
2. Throttle sweep (does anything buzz at a steady throttle)
3. Static thrust (how hard the power system pushes)

![Side view](img/test_stand_side.png)
![Top view](img/test_stand_top.png)

## How it works

Two printed saddles carry the wing on its lower surface, about 86 mm either side of the centreline, between the pod and the boom nacelles. Each saddle is shaped to the E395 lower surface at the 150 mm chord, with 3 mm of foam between the plastic and the wing. A raised lip in front of the leading edge takes the thrust: WhaleShark is a pusher, so the motor pushes the airplane forward into the lip rather than trying to pull it out of the stand. A strap runs through a tunnel in each saddle, directly under the spar, and over the top of the wing.

The saddles sit on a rectangular frame of 2x4 rails on edge. The frame ends 30 mm behind the trailing edge, so the prop overhangs the back of the frame with nothing under it, and the tips clear the bench by about 49 mm.

| Dimension | Value |
|---|---|
| Bench to wing chord line | 170 mm |
| Prop tip to bench | about 49 mm |
| Pod bottom to rear crossbar | about 46 mm |
| Saddle centres | 172 mm (86 mm each side of the centreline) |
| Saddle inner edge to pod side | about 19 mm (room for the strap) |
| Saddle outer edge to boom nacelle | about 36 mm |

## Parts

### Printed

| Part | File | Qty | Material | Notes |
|---|---|---|---|---|
| Wing saddle | `stl/stand/TestStand_WingSaddle.stl` | 2 | PLA or PETG (not LW-PLA) | Same part both sides |

Print settings: lay the part on its side (the flat 194 x 87 mm face on the plate) so the airfoil cradle prints as a smooth vertical wall and the windows need no supports. 0.20 mm layers, 3 walls, 15% gyroid, no supports, brim off. Both fit on one plate. The source is `stand/make_saddle.py`: change `H` or `RAIL` there if your board is not 89 mm tall, and re-run it.

### Wood and hardware

| Item | Qty | Notes |
|---|---|---|
| 2x4 (actual 38 x 89 mm), 450 mm | 2 | Rails, stood on edge |
| 2x4, 134 mm | 2 | Front and rear crossbars, on edge between the rails |
| 3 in (75 mm) wood screws | 8 | Two through each rail end into each crossbar |
| #8 x 1 in (4 x 25 mm) wood screws | 4 | Saddles to rails, through the flange holes |
| 3 mm craft foam (EVA) sheet | 1 | Lines both cradles and both leading-edge lips |
| 25 mm hook-and-loop or cam strap, 600 mm | 2 | One per saddle |
| Bar clamps or C-clamps | 2 | Clamp the frame to the bench for tests 1 and 2 |
| 12 mm wooden dowels (or round pencils), 200 mm | 3 | Rollers under the frame for test 3 |
| Luggage scale (digital, 0.01 kg) | 1 | Thrust reading |
| Strong cord, 1 m | 1 | Tether from the frame to the scale |
| Clamp or bench vise as an anchor | 1 | Holds the scale's far end |

## Build

1. **Cut the wood.** Two rails at 450 mm and two crossbars at 134 mm. Check that the crossbars are square so the rails end up parallel.
2. **Assemble the frame.** Stand both rails on edge, 172 mm apart centre to centre (134 mm clear between them). Fit the front crossbar flush with the front ends and the rear crossbar flush with the back ends. Pre-drill and drive two 3 in screws through each rail end into each crossbar.
3. **Print the saddles** (above). Check that the cradle surface is smooth; sand any seam bumps.
4. **Line the saddles.** Glue 3 mm craft foam onto the curved cradle and onto the back face of the leading-edge lip (contact cement or CA). Trim it flush.
5. **Mark the saddle position.** Measure 20 mm forward from the back end of each rail and mark it: that is where the back of each saddle flange goes. The lip ends up about 256 mm from the front of the frame, the wing's trailing edge 30 mm from the back, and the prop about 60 mm behind the frame.
6. **Fix the saddles.** Set a saddle on each rail with the lip facing the front. Centre it across the rail (it overhangs about 1 mm each side), pre-drill and drive a #8 screw through each flange hole.
7. **Dry fit the airplane, prop off.** Lower the wing onto both saddles and slide it forward until the leading edge touches both lips. The pod should hang between the saddles without touching them or the rear crossbar. Look under the prop: the motor shaft should be behind the back of the frame.
8. **Strap it.** Feed each strap through its saddle's tunnel, up the inboard side (between the saddle and the pod), over the top of the wing at the spar line, and down the outboard side. Pull it snug, not tight: the foam should compress slightly and the wing should not rock when you press a wingtip. Keep the strap off the aileron and its servo wire.
9. **Check clearances with the prop on, by hand.** Fit the prop, turn it slowly through a full turn and confirm it clears the frame, the bench and the straps by at least 30 mm everywhere. Remove the prop again until the test.

## Safety

The prop on a 4S 2814 at full throttle can cut deep. These rules apply to every test with the prop on.

- Nobody in the prop plane or behind it. Stand in front of the wing or to the side, ahead of the leading edge.
- Clamp the frame to the bench (tests 1 and 2) or tether it to an anchor (test 3) before arming.
- Arm from the transmitter only after you are standing clear. Have the arm switch under your thumb the whole time.
- Eye protection on.
- Keep loose items, cables, sleeves and the strap tails away from the back of the frame.
- Check the prop nut and the prop for cracks before every run, and the motor screws after every run.
- Full throttle in bursts of 5 s or less, with the airplane not moving. With no airflow, the ESC and battery heat faster than in flight; feel the motor after each burst.

## Test 1: tap test and slow-motion test

Frame clamped to the bench. Prop off for this one. Follow [RESONANCE.md](RESONANCE.md), "Tests before the first flight", steps 1 and 2, and write the numbers into its Measured table. Because the stand holds the airplane by the wing roots only, the boom and wing values it gives are close to what the airplane sees in flight.

## Test 2: throttle sweep

Frame clamped to the bench, prop on and balanced, INAV Configurator open on the gyro graph (or record the blackbox).

1. Arm, hold idle for 10 s.
2. Raise the throttle slowly from idle to full over about 30 s, then back down over 30 s.
3. Watch the boom tips, the tail and the wingtips. Note any throttle where something blurs or the gyro trace jumps above its neighbours.
4. Disarm, check every screw and bolt, the boom cross bolts and the control horns.

From the resonance study, the most likely buzz zones are 2,250 to 10,200 rpm (wing 2nd mode) and 5,850 to 9,000 rpm (boom 2nd mode). If one throttle point buzzes, balance the prop and repeat. If it still buzzes, note the throttle and avoid holding it in flight.

## Test 3: static thrust

1. Unclamp the frame. Lay the three dowels across the bench under the rails, one under each end and one in the middle, so the frame rolls freely forward and back.
2. Tie the cord around the front crossbar and lead it straight forward, level with the bench, to the luggage scale. Hook the scale's other end to the anchor. The cord should be taut with the throttle at zero.
3. Zero the scale (or read the resting value and subtract it).
4. Arm. Raise the throttle to 25%, 50%, 75% and full, holding each for 3 to 5 s, and read the scale and the INAV current and voltage at each step. Disarm between steps if anything moves.
5. Write the readings down:

| Throttle | Thrust (kg) | Current (A) | Voltage (V) |
|---|---|---|---|
| 25% | | | |
| 50% | | | |
| 75% | | | |
| 100% | | | |

The rollers keep friction small, but the reading is still a little low; treat it as a minimum. The thrust line sits about 120 mm above the cord, which tips the frame nose-down slightly; the airplane and frame are heavy enough that it stays flat, but if the rear lifts, stop and add weight over the rear crossbar.

What the result means: at the 1.2 kg target weight, a static thrust well above 1.2 kg means a comfortable hand launch. If full-throttle thrust is under about 0.8 kg (thrust-to-weight below roughly 0.7), check the prop direction and the motor wiring before flying.

## After the tests

- Write the measured frequencies into RESONANCE.md and the thrust table into your build log.
- Re-check every bolt, the boom cross bolts, control horns and the prop nut.
- Recharge the battery and check the CG again before the maiden flight.
