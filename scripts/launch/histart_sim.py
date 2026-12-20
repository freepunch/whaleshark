"""
WhaleShark hi-start (bungee) launch simulation, pitch plane only.

Vectorized: every parameter may be a scalar or a numpy array of length N, and all
N launches are stepped together with fixed-step RK4. Units SI, angles in radians.

Frame: X forward toward the stake, Z up. Stake (tubing anchor) at X = 0, Z = 0.
The airplane starts behind it at X0 = -(line + stretched tubing).

This is a desk model. Every number below that is not measured is marked EST.
"""
import numpy as np

G = 9.81
RHO = 1.225

BASE = dict(
    # airframe
    m=1.45,            # kg, EST all-up (1.35 to 1.55 expected)
    Iyy=0.07,          # kg m2, EST pitch inertia (tail ~0.13 kg at 0.6 m dominates)
    S=0.179, c=0.150,  # m2, m (CAD)
    CLa=5.2,           # 1/rad airplane lift slope, EST (wing AR 8 plus tail)
    a_off=0.0438,      # rad, body alpha offset so cruise (CL 0.21 at 25 m/s) trims at 0 body alpha
    CLmax=1.1,         # EST, same value used in STATUS weight analysis
    CD0=0.035, kind=0.0497,   # EST parasite drag, 1/(pi e AR) with e 0.8, AR 8
    SM=0.15,           # static margin, DESIGN.md (CG 45 to 50 mm, between best and pessimistic)
    Cmq=-15.0,         # 1/rad pitch damping, EST from tail volume 0.78 and arm 578 mm
    Cmd=1.28,          # 1/rad elevator power (TE up positive), EST tau 0.55, VH 0.78
    dmax=0.35,         # rad elevator travel (20 deg)
    # thrust (pusher, on body x axis, 5 mm below CG)
    T0=16.0,           # N static thrust at full throttle, EST until the test stand measures it
    thr_frac=0.75,     # fraction of static thrust at launch throttle (nav_fw_launch_thr ~1850)
    Vp=34.0,           # m/s pitch speed under load, EST (9x6, ~13,600 rpm)
    zt=0.005,          # m thrust line below CG
    motor_delay=0.6,   # s from launch detection to motor start (nav_fw_launch_motor_delay)
    spinup=0.1,        # s (nav_fw_launch_spinup_time)
    motor_ok=1.0,      # 0 = motor fails to start
    # flight controller (INAV NAV LAUNCH is angle mode holding a climb angle)
    fc=1.0,            # 1 = launch mode pitch hold, 0 = fixed elevator (manual)
    th_cmd=np.radians(18.0),
    Kp=2.0, Kd=0.20,
    d_manual=0.0,      # rad elevator if fc = 0
    # hook (body frame, relative to CG)
    xh=0.055,          # m ahead of CG
    h=0.046,           # m below CG (belly 37-40 mm below CG + pad + ring)
    kappa=np.radians(60.0),  # hook pin angle from straight down toward aft; ring slides off when line angle passes it
    muf=0.25,          # ring friction on the pin
    # bungee
    A=31.7e-6,         # m2 tubing section: 3/16 in ID x 1/16 in wall (5/16 OD)
    mu=0.40e6,         # Pa latex shear modulus, EST (calibrate with a luggage scale)
    Lt=8.0,            # m relaxed tubing length
    lam0=3.0,          # stretch ratio at release (stretched length / relaxed)
    Ll=20.0,           # m line
    rho_lat=950.0,     # kg/m3
    # launch
    Z0=1.7,            # m hook height at release
    th0=np.radians(10.0),  # release pitch
    V0=0.0,            # m/s push speed at release
    g0=np.radians(10.0),  # rad direction of the push above horizontal
    W=0.0,             # m/s headwind (stake upwind)
)


def tension(p, e):
    """Neo-Hookean tubing tension for elongation e (m); zero when slack."""
    lam = 1.0 + np.maximum(e, 0.0) / p["Lt"]
    T = p["A"] * p["mu"] * (lam - 1.0 / lam**2)
    return np.where(e > 0, T, 0.0)


def simulate(over=None, t_end=8.0, dt=0.001, record=False):
    p = {k: v for k, v in BASE.items()}
    if over:
        p.update(over)
    N = max(np.size(v) for v in p.values())
    p = {k: np.broadcast_to(np.asarray(v, float), (N,)).copy() for k, v in p.items()}

    m_tube = p["rho_lat"] * p["A"] * p["Lt"]
    a_stall = p["CLmax"] / p["CLa"] - p["a_off"]
    X0 = -(p["Ll"] + p["lam0"] * p["Lt"])
    Vs = np.sqrt(2 * p["m"] * G / (RHO * p["S"] * p["CLmax"]))

    # state: X, Z, Vx, Vz, th, q
    s = np.zeros((6, N))
    s[0] = X0 - p["xh"] * np.cos(p["th0"]) - p["h"] * np.sin(p["th0"])  # CG behind hook
    s[1] = p["Z0"]
    s[2] = p["V0"] * np.cos(p["g0"])
    s[3] = p["V0"] * np.sin(p["g0"])
    s[4] = p["th0"]
    on = np.ones(N, bool)

    out = dict(t_rel=np.full(N, np.nan), V_rel=np.full(N, np.nan), Z_rel=np.full(N, np.nan),
               X_rel=np.full(N, np.nan), phi_rel=np.full(N, np.nan),
               Tmax=np.zeros(N), nmax=np.zeros(N), amax=np.full(N, -9.0),
               Vmin_air=np.full(N, 99.0), Zmin=np.full(N, 99.0), thmax=np.full(N, -9.0),
               stall_t=np.zeros(N), stall_loaded_t=np.zeros(N), amax_fly=np.full(N, -9.0), Vmax=np.zeros(N), dsat_t=np.zeros(N))
    rec = []

    def deriv(s, t, on):
        X, Z, Vx, Vz, th, q = s
        vax, vaz = Vx + p["W"], Vz
        Va = np.hypot(vax, vaz) + 1e-6
        gam = np.arctan2(vaz, vax)
        al = th - gam
        al = (al + np.pi) % (2 * np.pi) - np.pi
        CLlin = p["CLa"] * (al + p["a_off"])
        stalled = al > a_stall
        CL = np.where(stalled, np.maximum(p["CLmax"] - 2.0 * (al - a_stall), 0.6), CLlin)
        CD = p["CD0"] + p["kind"] * np.minimum(CL, p["CLmax"]) ** 2 + np.where(stalled, 1.0 * (al - a_stall), 0.0)
        qd = 0.5 * RHO * Va**2
        L = qd * p["S"] * CL
        D = qd * p["S"] * CD
        ux, uz = vax / Va, vaz / Va
        Fx = L * (-uz) - D * ux
        Fz = L * ux - D * uz
        # thrust after launch detection (~t = 0) + motor delay
        ramp = np.clip((t - p["motor_delay"]) / p["spinup"], 0.0, 1.0) * p["motor_ok"]
        Tt = p["T0"] * p["thr_frac"] * ramp * np.clip(1.0 - Va / p["Vp"], 0.0, 1.0)
        Fx += Tt * np.cos(th)
        Fz += Tt * np.sin(th)
        M = Tt * p["zt"]
        # elevator: INAV launch mode pitch hold, or fixed
        de = np.where(p["fc"] > 0.5, p["Kp"] * (p["th_cmd"] - th) - p["Kd"] * q, p["d_manual"])
        sat = np.abs(de) >= p["dmax"]
        de = np.clip(de, -p["dmax"], p["dmax"])
        M += qd * p["S"] * p["c"] * (-p["CLa"] * p["SM"] * al + p["Cmd"] * de) \
            + 0.25 * RHO * p["S"] * p["c"] ** 2 * Va * p["Cmq"] * q
        # line force at hook
        ch, sh = np.cos(th), np.sin(th)
        rx = p["xh"] * ch + p["h"] * sh       # hook offset from CG, inertial (h below)
        rz = p["xh"] * sh - p["h"] * ch
        hx, hz = X + rx, Z + rz
        d = np.hypot(hx, hz) + 1e-9
        lx, lz = -hx / d, -hz / d             # unit vector hook -> stake
        e = d - p["Ll"] - p["Lt"]
        T = np.where(on, tension(p, e), 0.0)
        Fx += T * lx
        Fz += T * lz
        M += rx * (T * lz) - rz * (T * lx)
        meff = p["m"] + np.where(on, m_tube / 3.0, 0.0)
        ax = Fx / meff
        az = Fz / meff - G
        qdot = M / p["Iyy"]
        # line angle below body x axis
        lbx = lx * ch + lz * sh
        lbz = -lx * sh + lz * ch
        phi = np.arctan2(-lbz, lbx)
        aux = dict(Va=Va, al=al, T=T, e=e, n=L / (p["m"] * G), stalled=stalled, phi=phi, sat=sat, de=de, Tt=Tt)
        return np.array([Vx, Vz, ax, az, q, qdot]), aux

    t = 0.0
    nsteps = int(t_end / dt)
    for i in range(nsteps):
        k1, aux = deriv(s, t, on)
        k2, _ = deriv(s + 0.5 * dt * k1, t + 0.5 * dt, on)
        k3, _ = deriv(s + 0.5 * dt * k2, t + 0.5 * dt, on)
        k4, _ = deriv(s + dt * k3, t + dt, on)
        s = s + dt / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += dt
        # bookkeeping with aux from start of step
        alive = s[1] > -0.5
        out["Tmax"] = np.maximum(out["Tmax"], aux["T"])
        out["nmax"] = np.maximum(out["nmax"], np.where(t > 0.05, aux["n"], 0))
        if t > 0.15:
            out["amax"] = np.maximum(out["amax"], aux["al"])
            out["stall_t"] += np.where(aux["stalled"], dt, 0.0)
            out["amax_fly"] = np.where(aux["Va"] > Vs, np.maximum(out["amax_fly"], aux["al"]), out["amax_fly"])
            out["stall_loaded_t"] += np.where(aux["stalled"] & (aux["Va"] > 0.8 * Vs), dt, 0.0)
            out["Vmin_air"] = np.where(t > 0.3, np.minimum(out["Vmin_air"], aux["Va"]), out["Vmin_air"])
        out["dsat_t"] += np.where(aux["sat"], dt, 0.0)
        out["Zmin"] = np.minimum(out["Zmin"], s[1])
        out["thmax"] = np.maximum(out["thmax"], s[4])
        out["Vmax"] = np.maximum(out["Vmax"], aux["Va"])
        # ring release: line angle past hook pin + friction, or line slack
        rel = on & ((aux["phi"] > p["kappa"] + np.arctan(p["muf"])) | ((aux["e"] <= 0) & (t > 0.2)))
        if rel.any():
            out["t_rel"][rel] = t
            out["V_rel"][rel] = aux["Va"][rel]
            out["Z_rel"][rel] = s[1][rel]
            out["X_rel"][rel] = s[0][rel]
            out["phi_rel"][rel] = aux["phi"][rel]
            on = on & ~rel
        if record and i % 10 == 0:
            rec.append(dict(t=t, X=s[0].copy(), Z=s[1].copy(), th=s[4].copy(), Va=aux["Va"].copy(),
                            al=aux["al"].copy(), T=aux["T"].copy(), on=on.copy(), de=aux["de"].copy(),
                            Tt=aux["Tt"].copy()))
    out["Z_end"] = s[1]
    out["V_end"] = np.hypot(s[2] + p["W"], s[3])
    out["a_stall"] = a_stall
    out["layout"] = -X0
    out["m_tube"] = m_tube
    out["E_tube"] = p["A"] * p["Lt"] * p["mu"] / 2 * (p["lam0"] ** 2 + 2 / p["lam0"] - 3)
    out["T0_pull"] = tension(p, (p["lam0"] - 1) * p["Lt"])
    out["p"] = p
    if record:
        out["rec"] = rec
    return out


def vstall(m, CLmax=1.1, S=0.179):
    return np.sqrt(2 * m * G / (RHO * S * CLmax))


if __name__ == "__main__":
    o = simulate(record=False)
    for k in ["t_rel", "V_rel", "Z_rel", "X_rel", "phi_rel", "Tmax", "nmax", "amax", "Vmin_air",
              "Zmin", "thmax", "stall_t", "Z_end", "V_end", "T0_pull", "E_tube", "layout", "dsat_t"]:
        v = o[k]
        if k in ("phi_rel", "amax", "thmax"):
            v = np.degrees(v)
        print(f"{k:10s}", np.round(v, 2))
    print("a_stall deg", np.round(np.degrees(o["a_stall"]), 1), "Vs", round(float(vstall(1.45)), 2))
