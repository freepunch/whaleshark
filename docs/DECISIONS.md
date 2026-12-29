# Design decisions

A dated log of changes to the design and build plan and the reason for each. Newest first. Commit messages say what changed; this file says why.

## 2026-12-29

- **Launch settings corrected after reading the INAV 9.1 source.** The 250 ms motor delay was chosen so the prop would clear the hand, but INAV counts it from the start of the throw. It goes to 500 ms, with `nav_fw_launch_min_time` 500 so a bumped stick can't start the motor early. The arm switch flips to high for armed, which ExpressLRS needs. Not bench tested yet. Details in `INAV_CHECK.md`.

## 2026-12-22

- **Test stand corrections (Dec 26).** Found while checking whether Mako's motor could share the stand; nothing had been built. Channel screws go from M4 x 8 to M4 x 12, because an 8 mm screw through two 2.5 mm walls stops short of a nylock nut's ring. For the thrust test the dowels now run under a flat board, because a 12 mm dowel sits inside the crossbars' 43 mm open side. The cord moves from the front crossbar up to the wing supports, which cuts the estimated tipping push from about 2.4 to 0.5 N m, and a clamped wood stop is there in case the cord slips. Drawing: `stand/thrust_setup_view.py`.
- **Low saddles for the goBILDA stand (Dec 26).** The printer is free again, so the saddles are back, redesigned to sit on the 168 mm goBILDA supports (5.9 to 12.2 mm thick above the channel instead of 81 mm tall on a 2x4). They follow the E395 lower surface under 2 mm foam and carry the thrust on a lip with a tab over the channel end, replacing the standoffs. Side skirts run only from 62 to 98 mm behind the LE, between the uprights, which bolt to the outside of each support. The old 2x4 saddle STL is removed; `stand/make_saddle.py` stays for reference. Foam only remains a valid fallback.
- **Test stand rebuilt in goBILDA channel.** goBILDA parts are easier to get for the owner than lumber. Same layout as the 2x4 version (wing roots only, leading-edge stop, prop overhanging the back), raised so the chord line is 180 mm up and the prop tip clears the bench by about 62 mm. Drawings regenerate from `stand/gobilda_stand_views.py`.
- **Pod printed in PLA, motor mount (Rear) in PETG.** The owner chose PLA for the shells because the geometry is stiff; the PETG Rear keeps motor heat away from PLA. Bases bonded with CA plus epoxy fillets; the Rear is epoxied because CA bonds poorly to PETG.

## 2026-12-20

- **Maiden moved off Dec 22/23.** Dec 23 and 24 are forecast heavy rain with gusts above 20 mph, and the Bases and tail still had to print. Window A is Sat Dec 26 only if every check passes; otherwise early January. The rain days become build and test days, so the tests are not squeezed.
- **Bungee launch designed, not adopted for the maiden.** Short bungee (two 4 m legs of 3/16 in latex, 15 m line, 70 N measured pull), M4 set-screw hook in a bonded PETG pad 125 mm ahead of the wing LE. Simulated release about 20 m/s at 0.57 s. Fitted after the maiden.

- **First-flight CG confirmed at 42 to 50 mm behind the LE.** The owner confirmed the repo figure from the neutral point analysis over the older 37.5 mm (30 to 35 mm for first flights) in the Notion plan.
- **Spar tube from McMaster-Carr.** A 1000 mm tube cannot make the 1120 mm spar; the BOM now lists a separate tube of at least 1.2 m.

## 2026-12-19

- **Tail-lead wire channel in the Bases redesigned (v2).** The printed Bases came out with the channel full of slicer supports: its far end (the top when printed standing on the root face) was flat, and its floor sat 2.4 mm below the spanwise channel with a 2 mm overlap at the junction. v2 adds a 45 degree gable roof (support area in the channel down from about 290 mm2 to about 3 mm2), extends the channel inboard to x = 57 so its floor runs under the whole spanwise channel, and chamfers the step from the spanwise channel's top down to the tail-lead channel at 45 degrees. Both Bases need reprinting. The repo STLs for the Bases were also the original Dec 5 files until now; they are replaced with v2.
- **GPS flush in the middle bay door, at the rear (x = 224).** First placed on the front hatch, then on a raised deck between the hatches; the owner wanted it flush and off the battery lid. The rear of the door sits right above the back of the FC tray, so the cable run is a few centimetres. The cradle stops at x = 236 because the door's locking tabs start at 238. Trade-off: about 100 mm from the motor, so the compass may need disabling in INAV.
- **GPS cradle printed flush with the door edges.** The first version hung 0.6 mm below the door edges, which would have left the door floating off the bed when printed skin-up.
- **Receiver antennas out of the Middle sides under the wing, swept back 30°.** Protected from landings by the wing. Swept back as the owner asked, and placed only as far forward as needed to keep a 100 mm antenna's tip ahead of the prop disc (x = 243).
- **O4 antenna channels into the existing nose stubs.** The nose already had angled stubs with 4.2 mm bores for the antenna cables. The O4 Air Unit Pro's mushroom heads cannot pass through, and its U.FL connectors are fragile, so a 2 mm channel now runs from the front hatch opening into each stub; the cable is laid in from the side and clamped with a zip tie in a groove.
- **Front section reprint accepted, using a flight-buffer day.** The owner chose to reprint rather than modify the printed pod by hand.
- **Removable outer wing panels, one-piece spar.** The owner's intent: Middle 1 outward comes off for storage and transport; Bases stay on the pod. A split spar with joiners was offered to shorten the packed length and declined; the 1120 mm spar packs separately (poster tube or PVC pipe).
- **Spar 1120 mm instead of 1000 mm.** Measured from the CAD: the spar bore reaches into the tips, so a longer spar stiffens the outer wing and the tips trap it.
- **PLA control surfaces for the maiden.** Already printed, saves a full print day. Costs some tail weight (nose weight at the CG check) and slightly more flutter risk; fly the maiden at modest speed and swap to LW-PLA later.
- **Test stand saddles dropped from the print queue.** Foam blocks and a wood leading-edge stop do the same job.

## 2026-12-17

- **ELRS bound by binding phrase.** The R24-D was flashed with a phrase, so button binding failed; both sides now share a phrase, stored privately in Notion (not in this repo).

## 2026-12-16

- **Servo rail fix.** The header ground row was loose and the Vx2 bridge had been made between S5 and S6 (both unpowered). Replaced with a jumper from S4's Vx pin to S5's Vx pin.
- **Plate cleaning.** Failures traced partly to residue on the textured plate; wash with dish soap before tall prints.

## 2026-12-15

- **Prop-on test stand designed** (`docs/TEST_STAND.md`): holds the plane by the wing roots so booms and tail vibrate as in flight.
- **Resonance study** (`docs/RESONANCE.md`): estimates, to be checked with the tap test and throttle sweep.
- **Tall-part print settings:** Z hop, lower accelerations, overhang cooling and a 15 mm brim after a wing tip failed near the top.

## 2026-12-14 and earlier

- **Boom mount strengthened:** 95 mm deep nacelle socket with two M3 cross bolts; booms lengthened to 558 mm. The aft bolt hole was re-cut after the nacelle join filled it.
- **Inland LW-PLA is pre-foamed:** 210 °C, flow 0.98. The first prints used active-foaming settings and did not stick.
- **Plate/process rule:** one process per plate, after a mixed plate printed control surfaces with the wing process.
