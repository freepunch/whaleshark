"""Design point and sensitivity runs for the WhaleShark bungee launch. Writes results/*.csv."""
import csv, os
import numpy as np
from histart_sim import simulate, vstall, BASE

A1 = 31.7e-6          # one strand of 3/16 in ID x 1/16 in wall latex tubing
PULL = 70.0           # N, set at the field with a luggage scale
OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)


def lam_for_pull(A, mu, pull):
    """Stretch ratio that gives the target pull (neo-Hookean), by bisection."""
    lo, hi = 1.0, 6.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if A * mu * (mid - 1 / mid**2) < pull:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


DESIGN = dict(A=2 * A1, Lt=4.0, Ll=15.0, xh=0.17, h=0.048, kappa=np.radians(45),
              th0=np.radians(5), V0=3.0, g0=np.radians(20), th_cmd=np.radians(10),
              Z0=1.8, motor_delay=0.5)
DESIGN["lam0"] = lam_for_pull(DESIGN["A"], BASE["mu"], PULL)

CASES = [
    ("Design point", {}),
    ("Light, 1.35 kg", dict(m=1.35)),
    ("Heavy, 1.55 kg", dict(m=1.55)),
    ("Heavy, 1.55 kg, CLmax 1.0", dict(m=1.55, CLmax=1.0)),
    ("Stiffer tubing (+30%), pulled to 70 N", dict(mu=0.52e6, lam0=lam_for_pull(2 * A1, 0.52e6, PULL))),
    ("Softer tubing (-30%), pulled to 70 N", dict(mu=0.28e6, lam0=lam_for_pull(2 * A1, 0.28e6, PULL))),
    ("Stiffer tubing, stretched 3x without measuring", dict(mu=0.52e6, lam0=3.0)),
    ("Pull 55 N (stretch short)", dict(lam0=lam_for_pull(2 * A1, BASE["mu"], 55.0))),
    ("Let go with no push", dict(V0=0.0)),
    ("Push 5 m/s", dict(V0=5.0)),
    ("Nose 5 deg down at release", dict(th0=np.radians(-5))),
    ("Nose 15 deg up at release", dict(th0=np.radians(15))),
    ("Released low, 1.4 m", dict(Z0=1.4)),
    ("Headwind 3 m/s", dict(W=3.0)),
    ("Headwind 6 m/s", dict(W=6.0)),
    ("Tailwind 2 m/s (wrong way)", dict(W=-2.0)),
    ("CG forward (42 mm, margin 21%)", dict(xh=0.167, SM=0.21)),
    ("CG aft (50 mm, margin 10%)", dict(xh=0.175, SM=0.10)),
    ("Hook 40 mm further aft", dict(xh=0.13)),
    ("Hook 6 mm lower", dict(h=0.054)),
    ("Pitch inertia -30%", dict(Iyy=0.049)),
    ("Pitch inertia +30%", dict(Iyy=0.091)),
    ("Weak motor (12 N static)", dict(T0=12.0)),
    ("Motor does not start", dict(motor_ok=0.0)),
    ("Launch climb angle 18 deg (INAV default)", dict(th_cmd=np.radians(18))),
    ("No stabilisation (manual, elevator neutral)", dict(fc=0.0)),
]


def run(cases, t_end=6.0, record=False):
    over = {}
    keys = set(DESIGN) | {k for _, c in cases for k in c}
    for k in keys:
        vals = []
        for _, c in cases:
            d = dict(DESIGN)
            d.update(c)
            vals.append(d.get(k, BASE[k]))
        over[k] = np.array(vals, float)
    return simulate(over, t_end=t_end, record=record)


if __name__ == "__main__":
    o = run(CASES)
    p = o["p"]
    Vs = vstall(p["m"], p["CLmax"])
    rows = []
    for i, (name, _) in enumerate(CASES):
        rows.append(dict(
            case=name,
            pull_N=round(float(o["T0_pull"][i]), 0),
            stretch=round(float(p["lam0"][i]), 2),
            layout_m=round(float(o["layout"][i]), 1),
            release_t_s=round(float(o["t_rel"][i]), 2),
            release_speed_ms=round(float(o["V_rel"][i]), 1),
            release_over_stall=round(float(o["V_rel"][i] / Vs[i]), 2),
            release_height_m=round(float(o["Z_rel"][i]), 2),
            min_height_m=round(float(o["Zmin"][i]), 2),
            max_alpha_flying_deg=round(float(np.degrees(o["amax_fly"][i])), 1),
            stall_alpha_deg=round(float(np.degrees(o["a_stall"][i])), 1),
            time_above_stall_s=round(float(o["stall_loaded_t"][i]), 2),
            max_pitch_deg=round(float(np.degrees(o["thmax"][i])), 1),
            peak_hook_load_N=round(float(o["Tmax"][i]), 0),
            max_load_factor_g=round(float(o["nmax"][i]), 2),
            height_6s_m=round(float(o["Z_end"][i]), 1),
            speed_6s_ms=round(float(o["V_end"][i]), 1),
        ))
    with open(os.path.join(OUT, "sensitivity.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)
    print("design stretch", round(DESIGN["lam0"], 3), "Vs at 1.45", round(float(vstall(1.45)), 2),
          "tube mass kg", round(float(o["m_tube"][0]), 3), "energy J", round(float(o["E_tube"][0])))
