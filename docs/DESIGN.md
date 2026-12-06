# Design notes

## Requirements
Carry a DJI O4 FPV system and GPS for about 10 minutes on a 4S 2200 pack, cruise near 25 m/s, be printable on a hobby printer and repairable in sections. Pusher layout keeps the camera view clear and the prop behind the pilot's hand at launch.

## Wing
- As built: span 1191 mm, chord 150 mm, about 0.179 m2 including the pod section, aspect ratio about 8. The first sizing and the XFLR5 model used 1050 mm (0.1575 m2, aspect ratio 7).
- Reynolds number about 250,000 at 25 m/s.
- E395 chosen over AG35 after XFLR5 polars at Re 150k, 250k and 350k with Ncrit 7 (approximates the early transition caused by a printed surface). The E395 is thicker (room for a 10 mm spar), has a higher CL max and a gentler stall, at the cost of a little more cruise drag and a more negative pitching moment.
- 10 mm carbon spar at 30% chord.

## Stability
- XFLR5 VLM model at 1.2 kg, 25 m/s, CG at 25% MAC: negative Cm slope (statically stable), trim near 0 to 1 degree alpha, best L/D about 18.
- Tail volumes in the XFLR5 layout (400 mm arm): horizontal 0.61, vertical 0.064. As built (578 mm arm, 1191 mm span): horizontal about 0.78, vertical about 0.072. Targets were 0.50 and 0.040.
- The airplane changed after the analysis: longer span, tail arm from 400 to 578 mm, tail angle from 29 to 36.5 degrees. A rerun on the built geometry is an open item.

## Tail
- Inverted V, NACA 0012, 120 mm chord, flat panel length 187 mm. Panels rise 36.5 degrees from the boom ends to an apex 111 mm above the booms, pointing up so the tail clears the ground on belly landings.
- Ruddervators 167 x 40 mm, hinge 80 mm behind the panel LE.
- Booms are 10 mm carbon, 500 mm, 150 mm either side of centre, from 112.5 to 612.5 mm behind the wing leading edge. The tail leading edge sits 584.5 mm behind the wing leading edge. A 9-inch prop clears the booms by about 36 mm; a 10-inch prop by about 23 mm.

## Propulsion
- 2814 1400KV with APC 9x6EP: brisk.
- 2814 1000KV with a 10-inch pusher: slower and more efficient, same mount.
- Skywalker 50A ESC, about 20% above the motor's maximum current.

## Lessons from prototype 1
- In plain PLA the airframe balanced near 75% of chord. Tail mass is expensive; print the tail in LW-PLA and put electronics in the nose.
