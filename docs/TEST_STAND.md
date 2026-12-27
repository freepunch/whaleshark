# Test stand

A bench hold-down for running WhaleShark with the prop on, before the first flight. It holds the airplane by the wing roots only, so the booms, tail and wingtips are free to vibrate the way they will in the air. It is used for three tests:

1. Tap test and slow-motion test (natural frequencies, see [RESONANCE.md](RESONANCE.md))
2. Throttle sweep (does anything buzz at a steady throttle)
3. Static thrust (how hard the power system pushes)

![Side view](img/test_stand_gobilda_side.png)
![Top view](img/test_stand_gobilda_top.png)

## How it works

The frame is goBILDA U-channel. Each wing root rests on a chordwise wing support, 84 mm either side of the centreline, between the pod and the boom nacelles. The support is a flat channel topped with foam, so it carries the wing on its lower surface. Two foam-wrapped M4 standoffs just ahead of the leading edge take the thrust: WhaleShark is a pusher, so the motor pushes the airplane forward into the stops rather than out of the stand. A strap around each support at the spar line holds the wing down.

Each support sits on two uprights bolted to the outside of a rail. The rails sit on two crossbars that rest on the bench. The frame ends 30 mm behind the trailing edge, so the prop overhangs the back with nothing under it.

| Dimension | Value |
|---|---|
| Bench to wing chord line | 180 mm |
| Top of each wing support | 168 mm, plus about 10 mm of foam |
| Prop tip to bench | about 62 mm |
| Pod bottom to bench | about 145 mm (it hangs between the supports, above the crossbars) |
| Rail centres | 168 mm (84 mm each side of the centreline, 7 holes on the 24 mm grid) |
| Support inner edge to pod side | about 19 mm (room for the strap) |
| Prop behind the back of the frame | about 55 to 70 mm |

The E395 lower surface is not flat: from the chord line it drops about 4 mm near the leading edge and rises about 2 mm at 120 mm. Two ways to carry it:

- **Printed saddles (recommended if a printer is free).** `stl/stand/TestStand_Saddle_goBILDA.stl`, print two. Each sits on top of a wing support, follows the lower surface under a 2 mm foam liner, and has a lip ahead of the leading edge that takes the thrust, so the standoffs and the thick foam are not needed. A tab over the support's front end passes the thrust into the channel, and short skirts down both sides stop it sliding sideways. The skirts run only from 62 to 98 mm behind the leading edge, the gap between the two uprights, so they clear the uprights bolted to the outside of the support and leave the strap at the spar line free.
- **Foam only.** 10 mm foam on each support with a second strip on the rear half until the wing sits evenly, and the padded standoffs as the stop.

![Saddle on its support](img/test_stand_saddle_gobilda.png)

The earlier 2x4 frame and its tall saddles are retired; this version keeps the same layout (wing roots only, leading-edge stop, prop overhanging the back) with parts most FTC teams already have.

## Parts

All goBILDA U-channel is 48 x 48 mm with holes on the 24 mm and 8 mm patterns. Lengths are what this layout uses; anything within a hole or two works, as long as the support tops end up level with each other.

| Part | Qty | Use |
|---|---|---|
| U-channel, 384 mm (336 to 432 mm works) | 2 | Rails, along the airplane |
| U-channel, 240 mm (216 mm minimum) | 2 | Crossbars, under the rail ends |
| U-channel, 120 mm | 4 | Uprights, two per side |
| U-channel, 168 mm | 2 | Wing supports, along the chord |
| Printed saddles (`TestStand_Saddle_goBILDA.stl`) | 2 | Optional, replace the standoffs and thick foam. PLA or PETG, 4 walls, 25% infill, print standing on the side face (the airfoil profile flat on the plate), no supports |
| 2 mm craft foam or foam tape | | Liner on the saddle top and lip face |
| M4 standoffs, 24 to 30 mm | 4 | Leading-edge stops, two per support (foam-only version) |
| M4 x 12 mm socket head screws and M4 nylock nuts | 24 each | All channel joints, two screws per overlap. No washers: two channel walls are 5 mm and the nut is 5 mm, so an M4 x 8 never reaches the nut's nylon ring. With washers, go up to M4 x 14 or 16 |
| M4 x 8 mm socket head screws | 4 | The standoffs only (foam-only version) |
| 10 mm foam (or three layers of 3 mm craft foam) | 1 sheet | On top of each support, plus a rear-half strip |
| Heat-shrink, foam tape or tubing | | Pads the standoffs |
| 25 mm hook-and-loop or cam strap, 600 mm | 2 | One per support |
| Bar clamps or C-clamps | 2 | Clamp the crossbars to the bench for tests 1 and 2 |
| 1/2 in plywood, flat, 384 x 240 mm | 1 | Rolling board under both crossbars for test 3. It must not stick out behind the frame |
| M4 x 70 mm flat-head screws and M4 nylock nuts | 4 | Hold the board to the crossbars |
| 12 mm wooden dowels, straight, 260 mm | 2 | Rollers under the board for test 3 |
| Straight wood, 2x4 offcut, 240 mm | 1 | Front stop for test 3, clamped to the bench |
| Luggage scale (digital, 0.01 kg) | 1 | Thrust reading. A digital kitchen scale on its edge works instead; see Test 3 |
| Strong cord, 3 m | 1 | From both wing supports to the scale |
| Clamp or bench vise as an anchor | 1 | Holds the scale's far end, about 170 mm above the bench |

## Build

All positions are measured along the rails from their back ends.

1. **Crossbars.** Lay both 240 mm crossbars on the bench, open side down, under where the rail ends will go.
2. **Rails.** Lay the 384 mm rails on the crossbars, open side up, 168 mm apart centre to centre (seven holes on the 24 mm grid), flush with the crossbar ends. Bolt each crossing base to base with two screws. Check the frame is square: the diagonals should match.
3. **Uprights.** Bolt two 120 mm uprights to the outside wall of each rail, standing vertically with their bottoms flush with the rail bottom. The rear upright spans 30 to 78 mm from the back of the rail, the front one 150 to 198 mm. Two screws through the rail wall each.
4. **Wing supports.** Bolt a 168 mm channel, open side down, along the top of each pair of uprights, with its rear end 30 mm from the rail's back end and its top 168 mm above the bench. Two screws into each upright. Check both supports are the same height and level across the frame. **At least two threads must show past every nut.** If they don't, the screw is too short to lock.
5. **Saddles, if printed.** Line the top and the lip face of each saddle with 2 mm foam, then press it onto its support with the tab over the front end of the channel and the skirts over both sides. Skip steps 5a and 6.

   5a. **Leading-edge stops (foam-only version).** Screw two M4 standoffs upright into the top of each support, in the holes 6 to 12 mm from its front end, about 16 mm apart. Wrap them in heat-shrink or foam tape.
6. **Foam (foam-only version).** Stick 10 mm foam along the top of each support behind the stops. Add a strip about 85 mm long on the rear half.
7. **Dry fit the airplane, prop off.** Lower the wing onto both supports and slide it forward until the leading edge touches the stops (saddle lips or standoffs). The pod should hang between the supports without touching them, and the motor shaft should be behind the back of the frame. The wing should sit level on the foam; add or trim the rear strip until it does.
8. **Strap it.** Loop each strap around the support at the spar line (about 45 mm behind the leading edge), between the two uprights: up the inboard side between the support and the pod, over the top of the wing, down the outboard side. Snug, not tight; keep it off the aileron and its servo wire.
9. **Check clearances with the prop on, by hand.** Fit the prop, turn it slowly through a full turn and confirm at least 30 mm to the frame, the bench and the straps everywhere. Also check the ruddervator wires where they leave the trailing edge under each boom: the rear uprights sit just below there, so route the wires clear. Remove the prop until the test.

## Safety

The prop on a 4S 2814 at full throttle can cut deep. These rules apply to every test with the prop on.

- Nobody in the prop plane or behind it. Stand in front of the wing or to the side, ahead of the leading edge.
- Clamp the frame to the bench (tests 1 and 2) or set up the cord, the scale and the clamped front stop (test 3) before arming.
- Before every run, check that two threads show past every nut on the frame and that no screw turns by hand. The motor shakes this frame.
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

![Thrust test setup](img/test_stand_thrust.png)

1. Unclamp the frame. Set the plywood under both crossbars, flush with the front and back of the frame. Hold it on with four M4 x 70 flat-head screws, two in the middle part of each crossbar: heads sunk flush under the board, nuts on top.
2. Lay the two dowels across the bench and set the board on them, one below each crossbar. **Don't put the dowels straight under the crossbars.** Those channels face mouth down with a 43 mm gap, so a 12 mm dowel sits inside the gap and never rolls, or the frame drops off it.
3. Tie the cord to the front end of both wing supports, through a hole in the side of each at 144 mm (halfway up the channel), so a saddle's front tab isn't in the way. Bring the two sides together 800 mm or more ahead, so they pass the pod with about 20 mm to spare on each side, then lead one cord to the luggage scale. Hook the scale's other end to the anchor at the same height, so the cord is level. It should be taut with the throttle at zero. **Don't tie it to the front crossbar:** down there the thrust tries to tip the frame.
4. Clamp the 2x4 across the bench, 20 mm ahead of the board. It is there to stop the frame if the cord slips. Keep the space behind the frame empty: the prop is there.
5. Check that it rolls. Prop off: push the frame with a finger, and it should move both ways and keep level. Pull it slowly by the scale and read what it takes to creep. More than about 0.05 kg means something is dragging, so fix that first.
6. Zero the scale (or read the resting value and subtract it).
7. Arm. Raise the throttle to 25%, 50%, 75% and full, holding each for 3 to 5 s, and read the scale and the INAV current and voltage at each step. Disarm between steps if anything moves.
8. Write the readings down:

| Throttle | Thrust (kg) | Current (A) | Voltage (V) |
|---|---|---|---|
| 25% | | | |
| 50% | | | |
| 75% | | | |
| 100% | | | |

### Kitchen scale instead of the luggage scale

A digital kitchen scale standing on its edge works too: the frame pushes into it instead of pulling a cord.

1. **Check the scale reads off vertical.** Weigh something of about 1 kg flat, then prop the scale at 45 degrees and weigh it again: it should read about 0.71 of the flat value. If it does, it will read on its edge.
2. **Set it up.** Stand the scale on its edge with the platform facing the frame and its back against the clamped 2x4 (step 4), so the 2x4 takes the load. Centre it on the front crossbar, and put a small wood block on the crossbar's middle so the push lands near the middle of the platform. An off-centre push makes the frame yaw.
3. **Pod clearance.** The pod nose hangs about 17 mm past the front of the frame, 140 mm or more above the board. If the top of the scale is that high, add a spacer of 40 mm or more between the crossbar and the scale, or turn the scale so its short side is up. Keep about 20 mm between the nose and the scale.
4. **Tipping.** Pushing low, at the crossbar, puts the push about 150 mm under the prop shaft instead of 30 mm: about 2.4 N m nose-down at 16 N of thrust against the estimated 4.5 N m from the weight. It should stay flat, but put 1 to 2 kg (a full water bottle or two) low on the rear crossbar, between the rails and clear of the prop disc, for margin. If the rear dowel unloads, stop.
5. **Zero and run.** Roll the frame forward until the block just touches the platform, tare the scale in place, then run the same steps as above. Most kitchen scales switch off after a minute or two: wake it before each step and film the display.

The rollers keep friction small, but the reading is still a little low; treat it as a minimum. The prop shaft sits about 30 mm above the cord, so at 16 N of thrust the push to tip nose-down is about 0.5 N m, against roughly 4.5 N m from the weight of the airplane and frame (both estimated). It should stay flat. If the rear lifts, stop and check where the cord is tied.

What the result means: at the 1.2 kg target weight, a static thrust well above 1.2 kg means a comfortable hand launch. If full-throttle thrust is under about 0.8 kg (thrust-to-weight below roughly 0.7), check the prop direction and the motor wiring before flying.

## After the tests

- Write the measured frequencies into RESONANCE.md and the thrust table into your build log.
- Re-check every bolt, the boom cross bolts, control horns and the prop nut.
- Recharge the battery and check the CG again before the maiden flight.
