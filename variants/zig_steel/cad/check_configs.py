"""
Variant D: check BOTH documented course orders with the same parts.

A ("ziggurat", as built):  record course 400 below, speaker course 365 above.
B ("browse-first"):        speaker course 365 below, record course 400 above.
Same 10 parts, same 800.8 mm overall height (365+400 = 400+365), same top deck.
"""
import itertools, os, sys
import cadquery as cq
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _here)
import params as P
import model as M

OUT = os.path.join(os.path.dirname(_here), "out")
TOL = 1e-3


def build_config(order):
    """order = ('rec_first',) or ('spk_first',). Returns parts dict."""
    T = P.T
    zb = P.Z_BASE
    if order == "rec_first":
        h1, h2, plates = P.H_REC, P.H_SPK, ("K1", "K2")
        zmid = zb + h1 + T
    else:
        h1, h2, plates = P.H_SPK, P.H_REC, ("K2", "K1")
        zmid = zb + h1 + T
    ztop = zmid + h2 + T
    dA, _ = M.make_deck(P.W_BASE, zb, foot_holes=True, foot_bolt_out=False)
    dB, _ = M.make_deck(P.W_MID, zmid, foot_bolt_out=False)
    dC, _ = M.make_deck(P.W_TOP, ztop, strap_hole=True, foot_lip=True, up=True)
    k1 = [M.make_course_plate(zb, zmid - T, P.INTERIOR_W, s, foot=30.0,
                              foot_out=False, has_lip=False) for s in (1, -1)]
    k2 = [M.make_course_plate(zmid, ztop - T, P.INTERIOR_W, s, foot=20.0,
                              lip=40.0, foot_out=False,
                              lip_bolt_x=P.W_TOP / 2 - 10.0) for s in (1, -1)]
    # plate heights swap with the courses
    if order == "rec_first":
        K1, K2 = k1, k2
    else:
        K1, K2 = k2, k1
    p1 = [M.make_rear_panel(zb, zmid - T, P.INTERIOR_W)]
    p2 = [M.make_rear_panel(zmid, ztop - T, P.INTERIOR_W)]
    return dict(solids=dict(A=dA, B=dB, C=dC, K1=K1, K2=K2, P1=p1, P2=p2),
                zmid=zmid, ztop=ztop, h_rec=h1 if order == "rec_first" else h2,
                h_spk=h2 if order == "rec_first" else h1)


def vol(a, b):
    try:
        i = a.intersect(b)
        return 0.0 if i is None else i.Volume()
    except Exception:
        return -1.0


def check(order, label):
    cfg = build_config(order)
    S = cfg["solids"]
    flat = [("D1A", S["A"]), ("D1B", S["B"]), ("D1C", S["C"]),
            ("D2K1#1", S["K1"][0]), ("D2K1#2", S["K1"][1]),
            ("D2K2#1", S["K2"][0]), ("D2K2#2", S["K2"][1]),
            ("D3#1", S["P1"][0]), ("D3#2", S["P2"][0])]
    L = [f"## Configuration {label}", "",
         f"* record bay clear height {cfg['h_rec']:.1f} mm, speaker bay "
         f"{cfg['h_spk']:.1f} mm, turntable surface {cfg['ztop']:.1f} mm", ""]
    ok = True
    worst = 0.0
    for (na, sa), (nb, sb) in itertools.combinations(flat, 2):
        v = vol(sa, sb)
        worst = max(worst, abs(v))
        if abs(v) > TOL:
            ok = False
            L.append(f"* **FAIL** {na} vs {nb}: {v:.1f} mm3")
    L.append(f"* part-to-part interference: max {worst:.3f} mm3 -> "
             f"{'PASS' if worst <= TOL else 'FAIL'}")
    # equipment: build speakers/crate at the right levels for this order
    z_spk = cfg["zmid"] - cfg["h_spk"] if order == "spk_first" else cfg["zmid"]
    T = P.T
    # speakers sit on whichever deck is under the speaker course
    spk_z = (P.Z_BASE if order == "spk_first" else cfg["zmid"])
    rec_z = (cfg["zmid"] if order == "spk_first" else P.Z_BASE)
    # re-use the model's builders by shifting them in Z
    ms = M.make_speaker(1)
    dz = spk_z - P.Z_MID
    spk_u = ms.fuse(M.make_speaker(-1)).translate(cq.Vector(0, 0, dz))
    sl = M.make_speaker_lying(1)
    spk_l = sl.fuse(M.make_speaker_lying(-1)).translate(cq.Vector(0, 0, dz))
    cr = M.make_crate().translate(cq.Vector(0, 0, rec_z - P.Z_BASE))
    eqs = [("turntable", M.make_tt().translate(cq.Vector(0, 0, cfg["ztop"] - P.Z_TOP))),
           ("speakers upright", spk_u), ("speakers lying", spk_l), ("crate", cr)]
    w_eq = 0.0
    for name, e in eqs:
        for (pn, s) in flat:
            v = vol(s, e)
            w_eq = max(w_eq, abs(v))
            if abs(v) > TOL:
                ok = False
                L.append(f"* **FAIL** {name} vs {pn}: {v:.1f} mm3")
    L.append(f"* equipment interference: max {w_eq:.3f} mm3 -> "
             f"{'PASS' if w_eq <= TOL else 'FAIL'}")
    # clearances
    rec_w = P.W_BASE if order == "rec_first" else P.W_MID
    spk_w = P.W_MID if order == "rec_first" else P.W_BASE
    rows = [("crate width in its bay", rec_w, P.CRATE["W"]),
            ("crate depth", P.D_OVER - 2 * T - 2 * P.PANEL_CLEAR_Y, P.CRATE["D"]),
            ("crate height in its bay", cfg["h_rec"] - T, P.CRATE["H"]),
            ("speaker pair (lying) in its bay", spk_w, 2 * P.SPK_W),
            ("speaker pair (upright) in its bay", spk_w, 2 * P.SPK_WB),
            ("upright speaker height", cfg["h_spk"], P.SPK["H"] + P.PAD["h"] - P.PAD["comp"])]
    for (n, a, r) in rows:
        m = a - r
        L.append(f"* {n}: {a:.1f} vs {r:.1f} -> margin {m:.1f} mm "
                 f"{'PASS' if m > 0 else 'FAIL'}")
        if m <= 0:
            ok = False
    L.append(f"* **configuration {label}: {'PASS' if ok else 'FAIL'}**")
    return L, ok


def main():
    L = ["# Variant D - both documented course orders", "",
         "Same ten parts, same overall height; only the course order changes.",
         "Checks generated by `cad/check_configs.py`.", ""]
    a, oka = check("rec_first", "A - as built (record course below)")
    b, okb = check("spk_first", "B - browse-first (speaker course below)")
    L += a + [""] + b + ["", f"## Overall: {'BOTH CONFIGURATIONS PASS' if oka and okb else 'ITEMS FLAGGED'}"]
    with open(os.path.join(OUT, "cad_checks_configs.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
