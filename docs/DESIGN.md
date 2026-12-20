# Design notes

## Requirements
Carry a DJI O4 FPV system and GPS for about 10 minutes on a 4S 2200 pack, cruise near 25 m/s, be printable on a hobby printer and repairable in sections. Pusher layout keeps the camera view clear and the prop behind the pilot's hand at launch.

## Wing
- As built: span 1191 mm, chord 150 mm, about 0.179 m2 including the pod section, aspect ratio about 8. The first sizing and the XFLR5 model used 1050 mm (0.1575 m2, aspect ratio 7).
- Reynolds number about 250,000 at 25 m/s.
- E395 chosen over AG35 after XFLR5 polars at Re 150k, 250k and 350k with Ncrit 7 (approximates the early transition caused by a printed surface). The E395 is thicker (room for a 10 mm spar), has a higher CL max and a gentler stall, at the cost of a little more cruise drag and a more negative pitching moment.
- 10 mm carbon spar at 30% chord.

## Stability
- XFLR5 VLM model of the first layout (1050 mm span, 400 mm tail arm, 29 degree tail) at 1.2 kg, 25 m/s, CG at 25% MAC: negative Cm slope (statically stable), trim near 0 to 1 degree alpha, best L/D about 18.
- Tail volumes in the XFLR5 layout (400 mm arm): horizontal 0.61, vertical 0.064. As built (578 mm arm, 1191 mm span): horizontal about 0.78, vertical about 0.072. Targets were 0.50 and 0.040. Volumes use the projected tail areas (panel area times cos and sin of 36.5 degrees).

### Neutral point, as built (December 2026)
The XFLR5 model was not rerun. Instead `scripts/stability/neutral_point.py` models the built wing and inverted V-tail with a vortex lattice, then corrects for the pod and for tail effectiveness. It is a desk estimate, not a flight result.

| Case | Neutral point behind wing LE |
|---|---|
| Wing and tail only, ideal tail | 82 mm (54% chord) |
| Best estimate: tail effectiveness 0.85, pod 70 mm across | 73 mm (49% chord) |
| Pessimistic: tail effectiveness 0.70, pod 90 mm across | 65 mm (44% chord) |

A hand check with the classical tail-volume formula (downwash gradient about 0.3) gives about 56% chord for the ideal case, in line with the 54% above.

The same code puts the first layout's neutral point at 57 to 70 mm (38 to 47% chord), so the build moved it aft by about 10 mm. Static margin is (neutral point minus CG) / 150 mm.

| CG behind LE | % chord | Static margin, best estimate | Static margin, pessimistic |
|---|---|---|---|
| 30 mm | 20% | 29% | 24% |
| 37.5 mm (old target) | 25% | 24% | 19% |
| 45 mm | 30% | 19% | 14% |
| 50 mm | 33% | 16% | 10% |
| 58 mm | 39% | 10% | 5% |
| 112 mm (prototype 1 in plain PLA) | 75% | unstable | unstable |

What follows for the CG:
- First flights: 42 to 50 mm behind the LE (28 to 33% chord). That keeps at least 10% margin even in the pessimistic case.
- Forward of 42 mm is still stable, just nose-heavy: more up-trim, less elevator left to flare. 30 mm is a sensible forward limit.
- Do not go aft of 58 mm. Move aft from the first-flight band only after flying, in small steps, with a dive test at each step.
- Prototype 1 balanced aft of the neutral point in every case, so it would have been unstable. Balance remains the main risk.

Assumptions, all marked in the script:
- Geometry from DESIGN.md, BUILD.md and the to-scale views on the site: rectangular 1191 x 150 mm wing with no dihedral or twist, tail as described below, boom ends level with the wing chord plane.
- Pod 431 mm long, nose 221 mm ahead of the LE, 60 to 90 mm across. Its destabilising moment is a slender-body (Munk) estimate; it moves the neutral point forward by 2 to 3 mm.
- Tail effectiveness 0.70 to 0.85 covers the dynamic pressure loss at the tail, the real NACA 0012 lift slope at Re about 200,000 and the ruddervator gaps. The ideal VLM value is 1.0.
- Booms, the propeller and power effects are left out. A pusher propeller usually adds a little stability with power on, so leaving it out is on the safe side.
- Trim was not computed: it needs the wing and tail incidences, which are not recorded. The E395's negative pitching moment means the tail carries a down-load in cruise, more so with a forward CG.
- The neutral point is independent of weight, so the result holds at any all-up weight.

## Tail
- Inverted V, NACA 0012, 120 mm chord, flat panel length 187 mm. Panels rise 36.5 degrees from the boom ends to an apex 111 mm above the booms, pointing up so the tail clears the ground on belly landings.
- Ruddervators 167 x 40 mm, hinge 80 mm behind the panel LE.
- Booms are 10 mm carbon, 558 mm, 150 mm either side of centre, ending 612.5 mm behind the wing leading edge. The front 95 mm of each sits in a nacelle on the wing Base, epoxied and cross-bolted with two M3 bolts. The tail leading edge sits 584.5 mm behind the wing leading edge. A 9-inch prop clears the booms by about 36 mm; a 10-inch prop by about 23 mm.

## Propulsion
- 2814 1400KV with APC 9x6EP: brisk.
- 2814 1000KV with a 10-inch pusher: slower and more efficient, same mount.
- Skywalker 50A ESC, about 20% above the motor's maximum current.

## Lessons from prototype 1
- In plain PLA the airframe balanced near 75% of chord. Tail mass is expensive; print the tail in LW-PLA and put electronics in the nose.
