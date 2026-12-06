# Design notes

## Requirements
Carry a DJI O4 FPV system and GPS for about 10 minutes on a 4S 2200 pack, cruise near 25 m/s, be printable on a hobby printer and repairable in sections. Pusher layout keeps the camera view clear and the prop behind the pilot's hand at launch.

## Wing
- Span 1050 mm, chord 150 mm, area 0.1575 m2, aspect ratio 7.
- Reynolds number about 250,000 at 25 m/s.
- E395 chosen over AG35 after XFLR5 polars at Re 150k, 250k and 350k with Ncrit 7 (approximates the early transition caused by a printed surface). The E395 is thicker (room for a 10 mm spar), has a higher CL max and a gentler stall, at the cost of a little more cruise drag and a more negative pitching moment.
- 10 mm carbon spar at 30% chord.

## Stability
- XFLR5 VLM model at 1.2 kg, 25 m/s, CG at 25% MAC: negative Cm slope (statically stable), trim near 0 to 1 degree alpha, best L/D about 18.
- Horizontal tail volume 0.61 (target 0.50), vertical tail volume 0.064 (target 0.040).
- The tail was changed after the analysis (29 to 36.5 degrees). A rerun on the final geometry is an open item.

## Tail
- Inverted V, NACA 0012, 120 mm chord, flat panel length 187 mm. Panels rise 36.5 degrees from the boom ends to an apex 111 mm above the booms, pointing up so the tail clears the ground on belly landings.
- Ruddervators 167 x 40 mm, hinge 80 mm behind the panel LE.
- Booms are 10 mm carbon, 500 mm, mounted on the spar 150 mm either side of centre. A 9-inch prop clears them; a 10-inch prop clears by about 23 mm.

## Propulsion
- 2814 1400KV with APC 9x6EP: brisk.
- 2814 1000KV with a 10-inch pusher: slower and more efficient, same mount.
- Skywalker 50A ESC, about 20% above the motor's maximum current.

## Lessons from prototype 1
- In plain PLA the airframe balanced near 75% of chord. Tail mass is expensive; print the tail in LW-PLA and put electronics in the nose.
