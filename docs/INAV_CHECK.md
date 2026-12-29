# INAV settings check, December 29 2026

The December 21 bench diff (`inav/whaleshark_diff_2026-12-21_bench.txt`) read line by line against the INAV 9.1.0 and ExpressLRS 3.3.1 source code. This is code reading, not testing. Check every change on the bench with the **prop off**.

## Change before the maiden

| # | What | Now | Change to |
|---|---|---|---|
| 1 | Motor delay | 250 ms | `set nav_fw_launch_motor_delay = 500` |
| 2 | Sticks can cancel a launch | from the first moment | `set nav_fw_launch_min_time = 500` |
| 3 | Arm switch | armed when CH5 is **low** (`aux 0 0 0 950 1050`) | reverse CH5 in the radio, and `aux 0 0 0 1700 2100` |

**1. The motor delay runs from the throw, not the release.** INAV starts the timer once forward acceleration has been above 1.9 g for 40 ms, early in the throw (`navigation_fw_launch.c`). For a 10 m/s throw over 1.5 m of arm travel, 250 ms starts the motor about 25 ms after release. Over 2 m it starts about 50 ms before. With 500 ms, INAV's default, those become about 275 and 200 ms after. These are worked out for a smooth push from a standstill, not measured.

**2. A bumped stick hands the motor to the throttle stick.** Moving roll or pitch past the abort deadband cancels launch mode, even during the motor delay. The throttle stick is already up at that point, so the motor goes straight to that setting, possibly at the thrower's hand. `nav_fw_launch_min_time` makes INAV ignore the sticks for that long after it detects the launch.

**3. ExpressLRS needs CH5 high for armed.** [Its documentation](https://www.expresslrs.org/software/switch-config/) sets about 1000 as disarmed and 2000 as armed. With the switch backwards, the radio thinks the airplane is disarmed for the whole flight. In version 3.3.1 that turns off its jump to higher power when telemetry goes missing, if dynamic power is on. Change both ends in one session: reverse CH5 in the radio, set the INAV range, then check in the Receiver and Modes tabs that the safe position reads about 1000 and disarmed.

## Know before launching

- **Set the mode switch before arming.** INAV only allows launch mode if NAV LAUNCH was already on when it armed, and GPS speed was under 3 m/s. Arm in Manual and switch over, and launch mode never starts: the throttle stick runs the motor directly. The goggles must say AUTOLAUNCH before the throttle goes up.
- **After a launch that was called off, disarm and arm again.** Launch mode does not come back by itself.
- **Check the GPS fix yourself.** INAV only refuses to arm without one when a mode such as RTH is on a switch or is the failsafe. This setup has neither, so it arms with no fix and no warning. Without a fix, a failsafe is the blind spiral below.
- **Don't run with it.** With a GPS fix, 3 m/s or more while speeding up counts as a launch. Leave `nav_fw_launch_velocity` alone, though. That rule may also catch a throw too soft for the 1.9 g rule.
- **Take over with the right stick.** During launch, flipping the mode switch does nothing unless the throttle is low.
- **Hold the throttle stick at about half.** It takes over after launch mode ends (5 seconds, or 50 m up, then a 3 second blend). If the stick is low, the motor stops.

## Failsafe Land is not always a blind spiral

The build guide called it a motor-off spiral that needs no navigation. That is only true without GPS and height.

| | With GPS and barometer working | Without them |
|---|---|---|
| Path | Circles where it lost the signal, at the default 75 m radius | 20° left bank |
| Descent | Up to about 5 m/s | 10° nose down |
| Motor | Stopped | Stopped |

- **Room:** the circle is 150 m across.
- **20 second limit:** INAV disarms 20 seconds after failsafe starts (`failsafe_off_delay`), even if still flying. At 5 m/s that covers about 100 m. Stay under 60 m on the first flights.
- **Getting control back:** when the signal returns, move the right stick. It stays in failsafe until you do.

## Looked at and fine

- The failsafe starts about 1.2 s after the signal drops.
- INAV won't arm unless the throttle is low.
- The active control profile is 2, and its gains match profile 1. Make tuning changes in profile 2.
- With the motor off and sticks centred in Angle mode, the flight model glides at about 14 m/s and doesn't stall. That is an estimate.
