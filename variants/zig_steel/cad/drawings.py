"""Variant D (ziggurat) - A2 assembly drawing, generated from the same geometry."""
import os, sys
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(_here)), "cad"))
sys.path.insert(0, _here)
import cadquery as cq
import params as P
import model as M
import drawlib as D

OUT = os.path.join(os.path.dirname(_here), "out", "drawings")
W, H = 594, 420
MAT = "CRS 1.88 mm - powder coat TEXTURED BLACK (BK01)"


def place(sh, shape, view, xl, yb, scale, label=None, lw=0.6, dy=-9):
    vis, hid = D.project(shape, view)
    xs = [p[0] for pl in vis for p in pl]
    ys = [p[1] for pl in vis for p in pl]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    sh.view(vis, hid, xl - scale * x0, yb - scale * y0, scale, lw=lw)
    w, h = scale * (x1 - x0), scale * (y1 - y0)
    if label:
        sh.note(xl + w / 2, yb + dy, label, size=6.2, ha="center", weight="bold")
    return dict(ox=xl - scale * x0, oy=yb - scale * y0, xl=xl, yb=yb,
                xr=xl + w, yt=yb + h, w=w, h=h, scale=scale)


def main():
    os.makedirs(OUT, exist_ok=True)
    sh = D.Sheet(W, H, title="GI-RAD STAND, VARIANT D - COURSED ZIGGURAT",
                 number="GA-01Z", rev="Z0.9", scale_note="1:3.2",
                 subtitle="modular course stack: deck + 2 plates per course, "
                          "union speaker bay, speakers either way up",
                 material=MAT)
    parts = M.build()
    frame = cq.Compound.makeCompound(
        [s for pid in ("D1A", "D1B", "D1C", "D2K1", "D2K2", "D3")
         for s in parts[pid]["solids"]])
    near = cq.Compound.makeCompound(
        [parts[pid]["solids"][i] for pid, i in
         (("D1A", 0), ("D1B", 0), ("D1C", 0), ("D2K1", 0), ("D2K2", 0), ("D3", 0))])
    eq = cq.Compound.makeCompound(
        [M.make_tt(), M.make_speaker(1), M.make_speaker(-1), M.make_crate()])

    sc = 1 / 3.2
    v1 = place(sh, frame, "front", 30, 105, sc, "FRONT ELEVATION")
    v2 = place(sh, near, "side_r", 300, 105, sc, "SIDE ELEVATION (near plates removed)")
    v3 = place(sh, frame, "top", 452, 296, 1 / 5.5, "PLAN")

    xd = 272
    for a, b, t in ((0, P.Z_BASE, "32"), (P.Z_BASE, P.Z_MID, "402"),
                    (P.Z_MID, P.Z_TOP, "367")):
        sh.dim_v(v1["oy"] + sc * a, v1["oy"] + sc * b, xd, t, size=5.6)
    sh.dim_v(v1["oy"], v1["oy"] + sc * P.Z_TOP, xd + 14, f"{P.Z_TOP:.0f}", size=5.6)
    yb = v1["yb"] - 24
    sh.dim_h(v1["xl"], v1["xr"], yb, f"{P.W_BASE+2*P.T:.0f}")
    sh.dim_h(v1["xl"] + sc * (P.W_BASE / 2 - P.W_MID / 2),
             v1["xl"] + sc * (P.W_BASE / 2 + P.W_MID / 2), yb - 9, "576 union bay")
    sh.dim_h(v1["xl"] + sc * (P.W_BASE / 2 - P.W_TOP / 2),
             v1["xl"] + sc * (P.W_BASE / 2 + P.W_TOP / 2), yb - 18, "546 TT deck")
    sh.dim_h(v2["xl"], v2["xr"], v2["yb"] - 24, "400")
    sh.dim_h(v3["xl"], v3["xr"], v3["yb"] - 10, f"{P.W_BASE+2*P.T:.0f}")

    D_notes = [
        "1. VARIANT D - coursed ziggurat. Dimensions in mm, 1.88 mm CRS, 7 part",
        "   numbers / 10 pieces, 20 bends, powder coat BK01 after bending.",
        "2. Decks step 606 / 576 / 546 interior (15 mm per side). The ziggurat is",
        "   load-driven: the widest deck is at the bottom, where the crate mass is.",
        "3. Each course = one deck + two course plates. The plates stand on the",
        "   deck below with 30 mm inward feet (nut inside the course below) and are",
        "   lapped by the deck above (3 slots per side).",
        "4. The top deck is folded with its flanges UP: its plate rests on the",
        "   course-2 lips and the upstand forms a 30 mm lip around the turntable.",
        "5. Speaker bay takes the AR Powered Partner either way up:",
        "   (A) upright 150 x 196 plan x 270 H, 3 isolators each, toed in 20 deg;",
        "   (B) lying down 267 x 194 x 155 H, 4 isolators each, 1.88 mm.",
        "   Both arrangements are checked to 0 mm3 interference.",
        "7. Rearranging: decks may only be stacked in NON-INCREASING width",
        "   (606 >= 576 >= 546). The browse-first configuration swaps the record",
        "   and speaker courses and obeys this rule.",
        "8. Fasteners: 20 x M5x12 button head + DIN 6923 flanged locknut, head",
        "   inboard, nut on an outside or open-front face. 4 x M6 glides + nuts.",
        "9. No welding, drilling, tapping, filing or painting at assembly.",
        "10. Clear openings: record 606 x 393.8 x 398 H; speaker 576 x 400 x 365 H;",
        "    turntable surface 546 x 400 flat. Plinth top 942 above the floor.",
        "11. P5 wall strap is part of the standard kit (see the parent sheet S6).",
        "12. Exposed edges deburred, external corners R3 min.",
    ]
    sh.note(452, 262, "NOTES", size=5.8, weight="bold")
    yy = 257
    for t in D_notes:
        sh.note(452, yy, t, size=4.5)
        yy -= 3.8
    sh.save(os.path.join(OUT, "S1_GA-01Z_assembly.png"))


if __name__ == "__main__":
    main()
