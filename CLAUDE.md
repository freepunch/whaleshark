# WhaleShark: project context for Claude sessions

Read this first. It holds the rules, numbers and workflows that are not obvious from the code. The history behind them is in `docs/DECISIONS.md`; the current build state is in `docs/STATUS.md`.

## Hard rules

- **Never alter the Fusion file `pod1`.** It is the owner's reference work. All pod changes go in `pod2`.
- Never save a Fusion document unless the owner asks. Make the change, show it, let him save.
- Never glue the spar to anything (see Wing below).
- Commit messages end with the attribution lines the session provides. Always `git pull --rebase` before pushing: more than one Claude session works on this repo.
- Writing style for docs and the site: plain, specific, no em dashes, honest about what is estimated versus measured.

## Airframe numbers

| Item | Value |
|---|---|
| Span / chord | 1191 mm / 150 mm constant, E395 |
| Wing area | about 0.179 m² |
| Spar | 10 x 8 mm carbon tube, one piece, 1120 mm, at 30% chord. Max that fits is about 1127 mm (bore runs 523 mm into each wing from its root face; root faces at ±40.9 mm) |
| Booms | 10 x 8 mm carbon, 558 mm each, 300 mm apart; 95 mm sits in each nacelle; M3 cross bolts at 75 and 132.5 mm from the wing LE |
| Tail | Inverted V at 36.5°, tail LE 584.5 mm behind wing LE, tail arm 578 mm |
| Target AUW | 1.2 kg; practical ceiling 1.4 to 1.5 kg (hand launch and thrust, see STATUS) |
| Power | 2814 1400KV, APC 9x6EP pusher, 4S 2200. APC limit for thin electric props is about 16,700 rpm at 9 in |
| FC | Matek F405-WING-V2, INAV 9.1.0 (from the Dec 21 `diff all`), target MATEKF405SE |
| Video | DJI O4 Air Unit Pro (not the standard O4), on the FC 9 V pad, UART1 MSP DisplayPort |
| Radio | RadioMaster Boxer, internal ELRS 3.3.1 ISM2G4; receiver Matek R24-D ELRS 3.3.2 on UART2. Bound by binding phrase (button bind does not work on this receiver). The phrase is kept in the private Notion Electronics page, never in this public repo: anyone with it could bind a transmitter to the airplane |
| ESC | Hobbywing Skywalker 50A V2 on S1, red BEC wire removed; yellow programming lead unused; throttle range calibrated |
| Servos | S3 left aileron, S4 right aileron, S5 left ruddervator, S6 right ruddervator. S5-S9 are powered through a jumper from S4's Vx pin to S5's Vx pin (the Vx2 pad bridge) |
| Mixer | INAV "Airplane V-tail" preset with the pitch, roll and yaw signs all flipped. All directions checked in MANUAL and ANGLE on Dec 21; the weights are in the `inav/` diff |

## Coordinates

- Wing documents (WingL, WingR): x chordwise (0 = LE), y up, z spanwise (0 = root face).
- pod2 assembly: wing LE at x = 120.4, wing chord line at y = 34, booms on y = 50.2 at z = ±150, wing root faces at z = ±40.9. Units in scripts are cm (Fusion API); the numbers here are mm.
- Pod bodies in pod2 (x range): Front -101..115, Middle 115..273, Rear 273..330 (motor mount face at 330). Hatches: FrontBay -60..107.5 (battery bay), MiddleBay 130..257.5. Trays: BatteryTray -24..94, FCTray 140..240, VTXPlate -70.5..-28.5.
- Prop plane is roughly 355 to 370 mm; prop radius 114 mm.

## Pod features added Dec 19 (pod2)

- O4 antennas: 2 mm channels from the front hatch opening into the angled nose stubs (4.2 mm bore, at least 3.75 mm required), zip-tie groove on each stub. Antennas never need unplugging.
- GPS: flush in the MiddleBay door, 15 x 15 mm window centred at x = 224, 20.5 mm square cradle, 11 mm cable notch in the front wall, zip-tie slots at the board underside. Cradle bottom is flush with the door edges so it prints without supports. Assumes a 20 x 20 mm module whose underside sits 5.7 mm below the inner skin.
- Receiver antennas: 3.2 mm holes in the Middle sides at x = 243, y = 21, swept back 30° under the wing. Position assumes 100 mm antennas so the tips stay 25 mm ahead of the prop; move the holes forward 0.87 mm per extra mm of antenna.

## Wing

- Wire channels in each Base: spanwise channel x 57..72, y 5.9..10.9 the full Base span; tail-lead channel (v2, Dec 19) x 57..152, y 3.5..8.5, |z| 102..117 with a 45 degree gable roof to |z| 119.5 so it prints without supports, plus a 45 degree chamfer at the junction. Exits at the trailing edge under the boom. Never give an internal channel a flat roof facing away from the root face: the Bases print standing on the root face.

- Outer panels (Middle 1 + Middle 2 + Tip, CA'd together) are removable for transport and plug into the Base with the 15 mm airfoil tongue on Middle 1. Bases are epoxied to the pod and carry the booms. The spar slides out and is never glued; the tips trap it in flight. Tape across the joint for flight. Aileron leads unplug at the Middle 1 root.
- The owner wants a one-piece spar. Do not propose splitting it again.

## Printing

- Filament: Inland LW-PLA is pre-foamed: 210 °C, flow 0.98, textured plate. Not the active-foaming settings (245 °C, flow 0.6) that caused the first adhesion failure.
- Presets in `print/bambu/` (compatible_printers is empty so Bambu Studio accepts them on any printer; bump `version` after Bambu updates). Include Z hop 0.4 mm slope, lower accelerations and 15 mm brim for tall parts.
- One process per plate. Tall thin parts fail near the top from nozzle strikes; small features at the top (aileron ball) need a cooling tower beside them.
- Wash the textured plate with dish soap before tall prints; residue caused failures.

## Tools and IDs

- Site: whalesharkuav.com, Vercel project `prj_QI7jXI6YfmYCnkE6GkQLRoFZSrP0`, team `team_crIjaHabqyerDfLlHHxhwsfZ`. Deploys are manual: `create_deployment` with gitSource github freepunch/whaleshark ref main, target production.
- Notion: WhaleShark page `4369bd6f-3878-81dc-8cb9-fe5c8d936c64`; Finish plan data source `collection://4369bd6f-3878-8171-9f90-000b38505f78`; Electronics and INAV page `4369bd6f-3878-81ec-9060-f777b1b2e81d`.
- Fusion: project "Sample project", folder "Plane": pod2, WingL, WingR, WingLAileron, WingRAileron, tail2. STL exports go to `C:\Users\thetr\Documents\WhaleShark CAD\{pod,wing,tail}`; copy to `C:\Users\thetr\Documents\WhaleShark_export` to stage them into a cloud session.
- Ground station: AirAware, repo freepunch/adsb-scope.
