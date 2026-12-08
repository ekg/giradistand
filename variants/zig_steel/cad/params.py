"""
GI-RAD STAND, VARIANT D: COURSED "ZIGGURAT" PACK  --  revision Z0.9-PROVISIONAL
==============================================================================
A modular, re-arrangeable stack of COURSES.  Each course is two side plates and
one deck; the courses bolt together with the same M5 clamped joint as the
simplified design, so any course can be lifted out, swapped with another, or
another course added.

Why courses and not "boxes": a single-piece open-front box module at 566 mm wide
can only be ~196 mm tall inside SendCutSend's 762 mm flat-part limit (the blank
grows by 2x the wall height in the narrow direction).  A 400 mm-tall record
level is therefore *not* a one-piece part.  The course-and-plate system is the
manufacturable way to get the same modularity -- and it is stiffer: an angle-free
flat plate is weak out of plane, but the COURSE PLATES are short, and the decks
are continuous diaphragms, which is what the racking check now relies on.

Bays: the speaker bay is the UNION of both speaker orientations (576 W x 365 H,
which takes the pair upright *or* lying down), the deck widths step in by 20 mm
per side going up (the ziggurat), and the stack is 60 mm taller than the
dual-mode design.

mm, +X right, +Y front, +Z up.
"""

import math

IN = 25.4

# ---------------------------------------------------------------------------
# 1. Material / process -- identical to the parent design
# ---------------------------------------------------------------------------
MATERIAL = dict(
    name="Mild Steel CRS 1008/1010, 0.074 in (1.88 mm), 14 ga",
    E=200_000.0, G=77_000.0, fy=205.0, fu=340.0, rho=7.85e-6, nu=0.30,
    T=1.88, R_in=1.60, k_factor=0.40, bend_deduction_90=3.277,
    min_flange_formed=8.13, max_bend_len=1117.6,
    max_flat_x=762.0, max_flat_y=1117.6, max_coat_x=762.0, max_coat_y=914.4,
    coat_per_side=0.08,
)
T = MATERIAL["T"]
R_IN = MATERIAL["R_in"]
BD = MATERIAL["bend_deduction_90"]

# ---------------------------------------------------------------------------
# 2. Equipment  (the same cabinet, both ways up)
# ---------------------------------------------------------------------------
TT = dict(W=452.0, D=352.0, H=141.6, mass=8.0,
          foot_inset_x=42.0, foot_inset_y=45.0, foot_dia=38.0, foot_adjust=8.0,
          cover_open_rear=310.0)
SPK = dict(legs=(150.0, 196.0), H=270.0, mass=3.5, toe_deg=20.0)
SPK_W, SPK_D, SPK_H_LAY = 267.0, 194.0, 155.0
SPK_H = SPK["H"]


def _rot_bbox(legs, deg):
    t = math.radians(deg)
    pts = [(0.0, 0.0), (legs[0], 0.0), (0.0, legs[1])]
    r = [(x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t))
         for x, y in pts]
    xs = [p[0] for p in r]
    ys = [p[1] for p in r]
    return max(xs) - min(xs), max(ys) - min(ys)


SPK_WB, SPK_DB = _rot_bbox(SPK["legs"], -SPK["toe_deg"])
PAD = dict(dia=44.0, h=24.0, cap=2.75, comp=1.0, qty=3)
CRATE = dict(W=368.3, D=368.3, H=358.8, mass_empty=1.9, mass_loaded=22.0)

# ---------------------------------------------------------------------------
# 3. The stack: decks, courses, sizes
# ---------------------------------------------------------------------------
D_OVER = 400.0
Z_PLINTH = 32.0          # base deck top surface above the floor
FLANGE = 30.0            # deck down-flange depth
RACK_CORNER = T + 1.0
PAINT_CLR = 0.30

# deck widths (interior) step in by 2 x STEP per side going up -- the ziggurat
STEP = 15.0
W_BASE = 606.0
W_MID = W_BASE - 2 * STEP            # 576 -- the union speaker bay
W_TOP = W_MID - 2 * STEP             # 546 -- turntable platform

# course clear heights
H_REC = 400.0            # record level (crate 358.8 + margin)
H_SPK = 365.0            # speakers: 305 needed for the union + 60 of air ("a bit taller")

DECKS = [  # (name, z of deck top, interior width)
    ("A_BASE", Z_PLINTH),
    ("B_MID", Z_PLINTH + H_REC + T),
    ("C_TOP", Z_PLINTH + H_REC + T + H_SPK + T),
]
Z_BASE = DECKS[0][1]
Z_MID = DECKS[1][1]
Z_TOP = DECKS[2][1]
H_OVER = Z_TOP
WID = {"A_BASE": W_BASE, "B_MID": W_MID, "C_TOP": W_TOP}

INTERIOR_W = W_MID                     # the bay the equipment sees
TRAY_W = INTERIOR_W
SPK_GAP_L = INTERIOR_W - 2 * SPK_W - 2 * 6.0     # clearance between cabinets
SPK_GAP_U = INTERIOR_W - 2 * SPK_WB - 2 * 6.0
SPK_X_L = SPK_W / 2 + SPK_GAP_L / 2
SPK_X_U = SPK_WB / 2 + SPK_GAP_U / 2
SPK_Y_FRONT = D_OVER / 2 - 12.0

# ---------------------------------------------------------------------------
# 4. Hardware
# ---------------------------------------------------------------------------
BOLT = dict(size="M5", d=5.0, clearance=5.5, head_dia=9.5, head_h=2.75,
            length=12.0, grade="A2-70", nut="DIN 6923 M5 flanged locknut",
            preload_N=4200.0)
FOOT = dict(thread="M6", stud_len=35.0, base_dia=23.0, base_h=9.0,
            clearance=6.6, nut="DIN 6923 M6 flanged locknut h=6.0")
FOOT_X = W_BASE / 2.0 - 34.0
FOOT_Y = 183.0
PLATE_BOLT_Y = (-120.0, 0.0, 120.0)     # 3 per deck per side
PANEL_BOLT_Z = (110.0, 320.0)
TRAY_SLOT = (5.5, 6.8)
TRAY_SLOT_DROP = 12.0
PANEL_CLEAR_Y = 1.2
PANEL_FLANGE = 20.0
STRAP_HOLE = dict(x=0.0, y=-(D_OVER / 2 - 8.0), d=6.6)
STRAP = dict(w=25.0, foot=110.0, riser=250.0, wall=30.0, slot=40.0)

# course plates: one per side per course, spanning z0..z1
COURSES = [  # (name, z_bottom_of_course, z_top_of_course, deck_interior_width_below)
    ("K1", Z_PLINTH, Z_MID - T, W_BASE),
    ("K2", Z_MID, Z_TOP - T, W_MID),
]


def chains():
    return dict(
        overall_w=W_BASE + 2 * T,
        overall_d=D_OVER,
        stand_h=H_OVER,
        tt_top=Z_TOP + TT["H"],
        base_w=W_BASE, mid_w=W_MID, top_w=W_TOP,
        step=STEP,
        rec_bay=dict(w=W_BASE, d=D_OVER - T - PANEL_CLEAR_Y - T - PANEL_CLEAR_Y,
                     h=H_REC - T),
        spk_bay=dict(w=W_MID, d=D_OVER, h=H_SPK),
        spk_pair_u=2 * SPK_WB, spk_pair_l=2 * SPK_W,
        spk_gap_u=INTERIOR_W - 2 * SPK_WB - 12.0,
        spk_gap_l=INTERIOR_W - 2 * SPK_W - 12.0,
        spk_centres_u=2 * SPK_X_U, spk_centres_l=2 * SPK_X_L,
        margin_x=(W_TOP - TT["W"]) / 2,
        margin_y=(D_OVER - TT["D"]) / 2,
        crate_top=Z_BASE + CRATE["H"],
    )


def report():
    c = chains()
    print(f"overall {c['overall_w']:.1f} x {c['overall_d']:.1f} x {c['stand_h']:.1f} mm")
    print(f"decks  base {c['base_w']:.0f} / mid {c['mid_w']:.0f} / top {c['top_w']:.0f}"
          f"  (step {c['step']:.0f} per side)")
    print(f"record bay  {c['rec_bay']['w']:.1f} x {c['rec_bay']['d']:.1f} x "
          f"{c['rec_bay']['h']:.1f}")
    print(f"speaker bay {c['spk_bay']['w']:.1f} x {c['spk_bay']['d']:.1f} x "
          f"{c['spk_bay']['h']:.1f}")
    print(f"speaker pair upright {c['spk_pair_u']:.1f} / lying {c['spk_pair_l']:.1f}")
    print(f"speaker centres upright {c['spk_centres_u']:.1f} / lying "
          f"{c['spk_centres_l']:.1f}")
    print(f"turntable surface {c['stand_h']:.1f}, plinth top {c['tt_top']:.1f}, "
          f"side margin {c['margin_x']:.1f}")


if __name__ == "__main__":
    report()
