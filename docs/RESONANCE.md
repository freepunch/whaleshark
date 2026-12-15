# Resonance study

**Status: estimates, not yet measured.** Hand calculation with textbook beam formulas on the CAD geometry, December 2026. Measured values from the tap test below will be added beside the estimates.

## Bottom line

WhaleShark is unlikely to shake itself apart, but two of its higher modes sit inside the motor's running range, so prop balance and joint security matter more than usual.

- **First modes are safe.** Booms and wing bend first at about 13 to 27 Hz. The motor only passes through that range in the first second of spool-up (under 1,600 rpm), so it never dwells there.
- **Two higher modes overlap the throttle range.** Boom 2nd bending (about 195 to 300 Hz) is crossed by the once-per-rev shake from just above cruise to full throttle, and by blade pass at mid-throttle. Wing 2nd bending (about 75 to 170 Hz) is crossed between idle and cruise.
- **What decides whether that matters is the size of the push, not the frequency.** Balancing the prop is the single most effective fix, though blade-pass pulses remain, which is why the throttle sweep matters.
- **The bigger structural risks are not motor resonance:** control-surface flutter from linkage slop, and glued joints or screws working loose under vibration.

## Excitation: motor and prop

2814 1400KV motor, APC 9x6EP pusher, 4S. Once per revolution (1P) comes from prop or bell imbalance; twice per revolution (2P) from each blade passing through the wing's wake.

| Throttle | Motor speed (est.) | 1P | 2P |
|---|---|---|---|
| Idle (INAV throttle idle) | about 3,500 rpm | 58 Hz | 117 Hz |
| Cruise, about 25 m/s | about 11,000 rpm | 183 Hz | 367 Hz |
| Full throttle | about 16,500 rpm | 275 Hz | 550 Hz |

1400 KV x 14.8 V gives 20,700 rpm unloaded; a 9x6 prop under load typically pulls that down by about 20% at full throttle.

## Natural frequencies (estimated)

| Mode | Estimate | Range | Shape |
|---|---|---|---|
| Boom 1st bending | 17 Hz | 13 to 23 Hz | Tail bobs up and down or side to side |
| Wing 1st bending | 16 to 20 Hz | 12 to 27 Hz | Wingtips flap together |
| Wing 2nd bending | 100 to 130 Hz | 75 to 170 Hz | Wing bends in an S |
| Boom 2nd bending | 258 Hz | 195 to 300 Hz | Boom bends in an S between socket and tail |

Inputs:

- **Booms:** 10 x 8 mm carbon tube, EI about 29 N·m² (E 70 to 130 GPa), 60 g/m, free length 462.5 mm from the wing trailing edge to the tail. Modelled as a cantilever with a tip mass.
- **Tail mass per boom:** about 70 g (LW-PLA tail estimated at 108 g from CAD volume and the WingL_Tip weight ratio, plus two servos and linkages, shared by two booms).
- **Wing:** 555 mm semi-span from the pod, 150 to 250 g per side, EI 20 to 60 N·m² (spar alone, up to spar plus skin). Modelled as a uniform cantilever.
- **Soft socket:** an LW-PLA socket is not a perfect clamp; treating it as 15% extra boom length drops the boom modes about 20%, which sets the low end of each range.

Crossings (rpm where an excitation line runs through a band): wing 2nd by 2P at 2,250 to 5,100 rpm and by 1P at 4,500 to 10,200 rpm; boom 2nd by 2P at 5,850 to 9,000 rpm and by 1P from 11,700 rpm to full throttle.

## Risks and fixes

| Risk | Why it matters | Fix |
|---|---|---|
| Prop or motor imbalance | Drives the 2nd modes through most of the throttle range | Balance the prop on a magnetic balancer; check the motor bell spins without wobble |
| Control-surface flutter | A surface with slop can oscillate violently above some airspeed | No play at horn, clevis or servo arm; short stiff pushrods; snug hinges; no full-throttle dives on early flights |
| Tail boom twist | Twin-boom tails can shimmy if the booms twist relative to each other | 95 mm boom sockets with two M3 cross bolts; check the tail by hand before each flight |
| Joints working loose | Vibration loosens screws and cracks brittle glue | 30-minute epoxy on carbon; blue threadlocker on motor screws; recheck bolts after the first 3 flights |
| Gyro noise | Vibration at the FC makes INAV twitchy | Soft-mount the FC; keep INAV's gyro filters and dynamic notch on |

## Tests before the first flight

1. **Tap test (2nd modes).** Clamp the pod. Hold a phone 5 cm from a boom tip, run a spectrum-analyser app, flick the tail lightly. The strongest peak between 150 and 350 Hz is the boom 2nd mode. Repeat at mid-wing.
2. **Slow-motion test (1st modes).** Phone mics hear little below 30 Hz, so film the tail in slow motion after a firm tap and count swings per second. Expect roughly 13 to 23.
3. **Throttle sweep.** Props on, airplane strapped down, nobody in the prop arc. Sweep idle to full over about 30 s and back, watching the tail, booms and wingtips, with INAV Configurator's gyro graph open.

Pass: no visible blur at any steady throttle, no throttle point where the gyro trace jumps well above its neighbours, all screws and bolts still tight, no free play at any surface. If one throttle point buzzes, balance the prop and retest; if it persists, avoid holding that throttle.

## Limits

- Beam formulas, not a finite-element model. Coupled modes (tail tying the booms together, booms hanging off a flexing wing) are not modelled; expect measured values within roughly ±30%.
- Weights are estimates until every part is weighed; a 20% weight error shifts frequencies about 10%.
- Motor speeds are estimated from KV and typical load.
- Flutter speed is not calculated; it is handled by the slop check and a cautious first-flight envelope.

## Measured

| Mode | Estimate | Measured | Date |
|---|---|---|---|
| Boom 1st bending | 13 to 23 Hz | | |
| Boom 2nd bending | 195 to 300 Hz | | |
| Wing 2nd bending | 75 to 170 Hz | | |
