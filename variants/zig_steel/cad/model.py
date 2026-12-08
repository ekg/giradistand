"""
Variant D -- coursed ziggurat pack.  Parts:

  D1 DECK      x3 (606 / 566 / 526 interior)  folded tray, 4 down-flanges 30
  D2 COURSE    x4 (2 per course, mirrored)    plate 400 x H with a 30 mm inward foot
  D3 PANEL     x2                             flat rear diaphragm, one per course
  D4 STRAP     x1                             anti-tip strap
  D5 ABSORB    --                             purchased: 8 isolators, 25 M5, 4 feet

Interfaces (all the same clamped M5 joint as the parent design):
  deck flange -> course plate (3 bolts per side, horizontal, nut outside)
  course foot -> deck below  (2 bolts per side, vertical, nut underneath)
"""

import math
import cadquery as cq

import params as P
import sheetmetal as S

T = P.T


# ---------------------------------------------------------------------------
# decks
# ---------------------------------------------------------------------------
def make_deck(width, z_top, foot_holes=False, strap_hole=False,
              foot_bolt_out=None, foot_lip=False, up=False):
    body, spec = S.make_tray(width, P.D_OVER, P.FLANGE, P.FLANGE, z=z_top - T / 2.0)
    for sgn in (1, -1):
        for y in P.PLATE_BOLT_Y:
            body = S.slot_through(body, sgn * (width / 2 - T / 2), y,
                                  z_top - P.TRAY_SLOT_DROP,
                                  P.TRAY_SLOT[0], P.TRAY_SLOT[1], axis="X")
    if foot_holes:
        for sx in (1, -1):
            for sy in (1, -1):
                body = S.hole_through(body, sx * P.FOOT_X, sy * P.FOOT_Y,
                                      z_top + T, P.FOOT["clearance"], axis="Z",
                                      depth=3 * T)
    if strap_hole:
        body = S.hole_through(body, P.STRAP_HOLE["x"], P.STRAP_HOLE["y"],
                              z_top + T, P.STRAP_HOLE["d"], axis="Z", depth=3 * T)
    if foot_lip:
        # holes through this deck's end flange for the bolts into the course lips
        for sgn in (1, -1):
            for y in P.PLATE_BOLT_Y:
                body = S.hole_through(body, sgn * (width / 2 - 10.0), y,
                                      z_top - T, P.BOLT["clearance"], axis="Z",
                                      depth=3 * T)
    # holes for the foot bolts of the course standing on this deck
    if foot_bolt_out is not None:
        for sgn in (1, -1):
            for y in (-120.0, 120.0):
                xb = P.INTERIOR_W / 2 - 10.0
                body = S.hole_through(body, sgn * xb, y, z_top - T / 2,
                                      P.BOLT["clearance"], axis="Z", depth=3 * T)
    if up:
        zc = z_top - T / 2.0
        body = (body.translate(cq.Vector(0, 0, -zc)).mirror("XY")
                .translate(cq.Vector(0, 0, zc)))
    spec.update(z_top=z_top, w=width)
    return body.clean(), spec


# ---------------------------------------------------------------------------
# course plates: a 400 x H plate with a 30 mm foot turned INWARD, standing on the
# deck below and lapped by the deck above
# ---------------------------------------------------------------------------
def make_course_plate(z0, z1, bay_w, sign=1, foot=20.0, lip=0.0, foot_out=True,
                      lip_bolt_x=None, has_lip=None):
    """Vertical side plate of one course.

    bay_w    : clear width of the bay this plate walls (both faces at +-bay_w/2
               inner face), so the bay keeps its own width
    foot     : horizontal foot at the bottom, bolted into the deck below
               (outward when there is room, inward when the deck below is flush)
    lip      : inward lip at the top, supporting a narrower deck above
    """
    has_lip = (lip > 0) if has_lip is None else has_lip
    H = z1 - z0
    x_in = sign * (bay_w / 2.0)
    x_out = sign * (bay_w / 2.0 + T)
    body = cq.Solid.makeBox(T, P.D_OVER, H,
                            cq.Vector(min(x_out, x_in), -P.D_OVER / 2, z0))
    if foot_out:
        x_f0 = x_out
        foot_s = cq.Solid.makeBox(foot, P.D_OVER, T,
                                  cq.Vector(min(x_f0, x_f0 + sign * foot),
                                            -P.D_OVER / 2, z0))
    else:
        # inward: from the plate's inner face towards the bay centre
        foot_s = cq.Solid.makeBox(foot, P.D_OVER, T,
                                  cq.Vector(min(x_in - sign * foot, x_in),
                                            -P.D_OVER / 2, z0))
    body = body.fuse(foot_s).clean()
    if lip > 0:
        lip_s = cq.Solid.makeBox(lip, P.D_OVER, T,
                                 cq.Vector(min(x_in, x_in - sign * lip),
                                           -P.D_OVER / 2, z1 - T))
        body = body.fuse(lip_s).clean()
    # slots for a deck that laps the plate from outside (3 per side)
    if not has_lip:
        for y in P.PLATE_BOLT_Y:
            body = S.slot_through(body, sign * (bay_w / 2 + T / 2), y,
                                  z1 + T - P.TRAY_SLOT_DROP,
                                  P.TRAY_SLOT[0], P.TRAY_SLOT[1], axis="X")
    else:
        # holes through the top lip, under the narrower deck's end flange
        lx = lip_bolt_x if lip_bolt_x is not None else (bay_w / 2 - lip / 2)
        for y in P.PLATE_BOLT_Y:
            body = S.hole_through(body, sign * lx, y, z1 - T / 2,
                                  P.BOLT["clearance"], axis="Z", depth=3 * T)
    # holes for the rear-panel bolts (2 per course, through the plate face)
    ypanel = -P.D_OVER / 2 + P.T + P.PANEL_CLEAR_Y + 10.0
    for z in (z0 + 2 * T + 90.0, z1 - 2 * T - 90.0):
        body = S.hole_through(body, sign * (bay_w / 2 + T / 2), ypanel, z,
                              P.BOLT["clearance"], axis="X")
    # holes through the foot, into the deck below
    for y in (-120.0, 120.0):
        xb = (x_out + sign * 5.0) if foot_out else (x_in - sign * foot / 2)
        body = S.hole_through(body, xb, y, z0 + T / 2, P.BOLT["clearance"],
                              axis="Z", depth=3 * T)
    return body.clean()


def make_rear_panel(z0, z1, w, sign_ignore=1):
    """Rear diaphragm: a C-channel with forward flanges, bolted to both plates.

    The flat plate version could not be bolted at all (a bolt through the side
    plate would have entered the panel's 1.88 mm edge); the 20 mm forward
    flanges give it a face to clamp, exactly as in the parent design.
    """
    h = (z1 - z0) - 2 * T
    wpanel = w - 2 * P.PAINT_CLR
    y0 = -P.D_OVER / 2 + T + P.PANEL_CLEAR_Y
    web = cq.Solid.makeBox(wpanel, T, h, cq.Vector(-wpanel / 2, y0, z0 + T))
    body = web
    for sgn in (1, -1):
        fl = cq.Solid.makeBox(T, 20.0, h,
                              cq.Vector(sgn * wpanel / 2 - (T if sgn > 0 else 0),
                                        y0, z0 + T))
        body = body.fuse(fl).clean()
    for sgn in (1, -1):
        for z in (z0 + 2 * T + 90.0, z1 - 2 * T - 90.0):
            body = S.hole_through(body, sgn * (wpanel / 2 - T / 2),
                                  y0 + 10.0, z, P.BOLT["clearance"], axis="X")
    return body.clean()


def make_bolt_h(x_sign, y, z, x_face, nut_face=None):
    """Horizontal bolt: head inboard bearing on x_face, nut outside bearing on
    nut_face (defaults to x_face + 2T, i.e. a plate lapping the flange)."""
    d = P.BOLT
    nf = abs(nut_face) if nut_face is not None else abs(x_face) + 2 * T
    head = cq.Solid.makeCylinder(d["head_dia"] / 2, d["head_h"],
                                 cq.Vector(x_face - x_sign * d["head_h"], y, z),
                                 cq.Vector(x_sign, 0, 0))
    shank = cq.Solid.makeCylinder(d["d"] / 2, (nf - abs(x_face)) + 8.0,
                                  cq.Vector(x_face - x_sign * d["head_h"], y, z),
                                  cq.Vector(x_sign, 0, 0))
    nut = cq.Solid.makeCylinder(5.9, 5.0, cq.Vector(x_sign * nf, y, z),
                                cq.Vector(x_sign, 0, 0))
    return head.fuse(shank).fuse(nut)


def make_bolt_v(x, y, z_top):
    """Vertical bolt through a course foot into the deck below, nut underneath."""
    d = P.BOLT
    head = cq.Solid.makeCylinder(d["head_dia"] / 2, d["head_h"],
                                 cq.Vector(x, y, z_top), cq.Vector(0, 0, 1))
    shank = cq.Solid.makeCylinder(d["d"] / 2, d["length"],
                                  cq.Vector(x, y, z_top), cq.Vector(0, 0, -1))
    nut = cq.Solid.makeCylinder(5.9, 5.0, cq.Vector(x, y, z_top - 3 * T - 5.0),
                                cq.Vector(0, 0, 1))
    return head.fuse(shank).fuse(nut)


def make_foot(sx, sy):
    d = P.FOOT
    x, y = sx * P.FOOT_X, sy * P.FOOT_Y
    base = cq.Solid.makeCylinder(d["base_dia"] / 2, d["base_h"],
                                 cq.Vector(x, y, 0.0), cq.Vector(0, 0, 1))
    stud = cq.Solid.makeCylinder(3.0, d["stud_len"], cq.Vector(x, y, d["base_h"]),
                                 cq.Vector(0, 0, 1))
    nut = cq.Solid.makeCylinder(6.4, 6.0, cq.Vector(x, y, P.Z_BASE),
                                cq.Vector(0, 0, 1))
    return base.fuse(stud).fuse(nut)


def make_strap():
    w, foot, riser, wall = (P.STRAP["w"], P.STRAP["foot"], P.STRAP["riser"],
                            P.STRAP["wall"])
    foot_s = cq.Solid.makeBox(w, foot, T, cq.Vector(-w / 2, 0, 0))
    foot_s = foot_s.cut(cq.Solid.makeBox(6.6, P.STRAP["slot"], T + 2,
                                         cq.Vector(-3.3, 55.0, -1)))
    riser_s = cq.Solid.makeBox(w, T, riser, cq.Vector(-w / 2, foot - T, 0))
    wall_s = cq.Solid.makeBox(w, T, wall, cq.Vector(-w / 2, foot - T, riser))
    wall_s = wall_s.cut(cq.Solid.makeCylinder(3.3, T + 2,
                                              cq.Vector(0, foot - 2 * T - 1,
                                                        riser + wall / 2),
                                              cq.Vector(0, 1, 0)))
    return foot_s.fuse(riser_s).fuse(wall_s).clean()


# ---------------------------------------------------------------------------
# equipment envelopes (both speaker arrangements)
# ---------------------------------------------------------------------------
def make_tt():
    return cq.Solid.makeBox(P.TT["W"], P.TT["D"], P.TT["H"],
                            cq.Vector(-P.TT["W"] / 2, -P.TT["D"] / 2, P.Z_TOP))


def _spk_local():
    legs = P.SPK["legs"]
    wire = (cq.Workplane("XY")
            .polyline([(0, 0), (legs[0], 0), (0, legs[1])]).close().wires().val())
    sol = cq.Solid.extrudeLinear(wire, [], cq.Vector(0, 0, P.SPK["H"]))
    return sol.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), -P.SPK["toe_deg"])


def _spk_shift(sign):
    sol = _spk_local()
    if sign > 0:
        sol = sol.mirror("YZ")
    bb = sol.BoundingBox()
    dx = (-(P.INTERIOR_W / 2 - 6.0) - bb.xmin if sign < 0
          else (P.INTERIOR_W / 2 - 6.0) - bb.xmax)
    return dx, P.SPK_Y_FRONT - bb.ymax


def _spk_map(sign, x, y):
    t = math.radians(-P.SPK["toe_deg"])
    xr = x * math.cos(t) - y * math.sin(t)
    yr = x * math.sin(t) + y * math.cos(t)
    if sign > 0:
        xr = -xr
    dx, dy = _spk_shift(sign)
    return xr + dx, yr + dy


def make_speaker(sign=1):
    sol = _spk_local()
    if sign > 0:
        sol = sol.mirror("YZ")
    dx, dy = _spk_shift(sign)
    return sol.translate(cq.Vector(dx, dy, P.Z_MID + P.PAD["h"]))


def _pad_x_limit():
    """Largest |x| a pad centre may take without overlapping the course foot."""
    return P.INTERIOR_W / 2.0 - 20.0 - P.PAD["dia"] / 2.0 - 2.0


def pad_points(sign=1):
    legs = P.SPK["legs"]
    verts = [(0.0, 0.0), (legs[0], 0.0), (0.0, legs[1])]

    def ang(i):
        a, b, c = verts[i], verts[(i + 1) % 3], verts[(i + 2) % 3]
        v1 = (b[0] - a[0], b[1] - a[1])
        v2 = (c[0] - a[0], c[1] - a[1])
        dot = v1[0] * v2[0] + v1[1] * v2[1]
        return math.degrees(math.acos(max(-1.0, min(1.0, dot / (
            math.hypot(*v1) * math.hypot(*v2))))))
    cx = sum(v[0] for v in verts) / 3.0
    cy = sum(v[1] for v in verts) / 3.0
    out = []
    r = P.PAD["dia"] / 2.0
    for i, v in enumerate(verts):
        d = r / math.sin(math.radians(ang(i) / 2.0)) + 6.0
        dx, dy = cx - v[0], cy - v[1]
        ln = math.hypot(dx, dy)
        px, py = _spk_map(sign, v[0] + d * dx / ln, v[1] + d * dy / ln)
        lim = _pad_x_limit()
        out.append((max(-lim, min(lim, px)), py))
    return out


def make_pads(sign=1):
    r = P.PAD["dia"] / 2.0
    sol = None
    for (gx, gy) in pad_points(sign):
        c = cq.Solid.makeCylinder(r, P.PAD["h"],
                                  cq.Vector(gx, gy, P.Z_MID), cq.Vector(0, 0, 1))
        sol = c if sol is None else sol.fuse(c)
    return sol


def make_speaker_lying(sign=1):
    W, Dd, H = P.SPK_W, P.SPK_D, P.SPK_H_LAY
    y0 = P.SPK_Y_FRONT - Dd
    z0 = P.Z_MID + P.PAD["h"]
    wire = cq.Workplane("YZ").polyline(
        [(y0, z0), (y0 + Dd, z0), (y0, z0 + H)]).close().wires().val()
    sol = cq.Solid.extrudeLinear(wire, [], cq.Vector(W, 0, 0))
    return sol.translate(cq.Vector(sign * P.SPK_X_L - W / 2, 0, 0))


def pad_points_lying(sign=1):
    W, Dd = P.SPK_W, P.SPK_D
    yc = P.SPK_Y_FRONT - Dd / 2
    lim = _pad_x_limit()
    pts = [(sign * P.SPK_X_L + sx * (W / 2 - 30), yc + sy * (Dd / 2 - 30))
           for sx in (1, -1) for sy in (1, -1)]
    return [(max(-lim, min(lim, x)), y) for (x, y) in pts]


def make_pads_lying(sign=1):
    r = P.PAD["dia"] / 2.0
    sol = None
    for (gx, gy) in pad_points_lying(sign):
        c = cq.Solid.makeCylinder(r, P.PAD["h"],
                                  cq.Vector(gx, gy, P.Z_MID), cq.Vector(0, 0, 1))
        sol = c if sol is None else sol.fuse(c)
    return sol


def make_crate():
    y_rear = -P.D_OVER / 2 + T + P.PANEL_CLEAR_Y + T + 2.0
    return cq.Solid.makeBox(P.CRATE["W"], P.CRATE["D"], P.CRATE["H"],
                            cq.Vector(-P.CRATE["W"] / 2, y_rear, P.Z_BASE))


# ---------------------------------------------------------------------------
def build():
    parts = {}
    dA, _ = make_deck(P.W_BASE, P.Z_BASE, foot_holes=True, foot_bolt_out=False)
    dB, _ = make_deck(P.W_MID, P.Z_MID, foot_bolt_out=False)
    # the turntable deck's flanges turn UP (it is a shallow tray that sits on the
    # course lips) -- mirrored from the same folded part, one extra operation is
    # avoided by simply building it inverted
    dC, _ = make_deck(P.W_TOP, P.Z_TOP, strap_hole=True, foot_lip=True, up=True)
    parts["D1A"] = dict(name="DECK 606", qty=1, solids=[dA])
    parts["D1B"] = dict(name="DECK 566", qty=1, solids=[dB])
    parts["D1C"] = dict(name="DECK 526", qty=1, solids=[dC])
    # course 1: bay = the union speaker width; foot outward onto the wider base
    # deck; the middle deck (same width) laps the plates from outside
    k1 = [make_course_plate(P.Z_BASE, P.Z_MID - T, P.INTERIOR_W, s, foot=20.0,
                            foot_out=False, has_lip=False) for s in (1, -1)]
    # course 2: bay = same width; foot inward (the deck below is flush); top lip
    # supports the narrower turntable deck
    k2 = [make_course_plate(P.Z_MID, P.Z_TOP - T, P.INTERIOR_W, s, foot=20.0,
                            lip=40.0, foot_out=False,
                            lip_bolt_x=P.W_TOP / 2 - 10.0) for s in (1, -1)]
    parts["D2K1"] = dict(name="COURSE PLATE 400", qty=2, solids=k1)
    parts["D2K2"] = dict(name="COURSE PLATE 365", qty=2, solids=k2)
    parts["D3"] = dict(name="REAR PANEL", qty=2,
                       solids=[make_rear_panel(P.Z_BASE, P.Z_MID - T, P.INTERIOR_W),
                               make_rear_panel(P.Z_MID, P.Z_TOP - T, P.INTERIOR_W)])
    parts["D4"] = dict(name="WALL STRAP", qty=1, solids=[make_strap()])
    return parts


def bolt_list():
    """Every bolt, derived from the joints that actually exist:

    * 6 horizontal: the middle deck's end flanges lap the K1 plates (3 per side)
    * 8 vertical foot bolts: K1 stands on D1A, K2 stands on D1B (2 per side each)
    * 6 vertical lip bolts: the top deck sits on the K2 lips (3 per side)
    """
    out = []
    half = P.INTERIOR_W / 2
    # horizontal deck-flange -> K1 plate (the mid deck laps the plates)
    for sgn in (1, -1):
        for y in P.PLATE_BOLT_Y:
            out.append(("h", sgn, y, P.Z_MID - P.TRAY_SLOT_DROP, half - P.T))
    # foot bolts, K1 on the base deck and K2 on the mid deck
    for z0 in (P.Z_BASE, P.Z_MID):
        for sgn in (1, -1):
            for y in (-120.0, 120.0):
                out.append(("v", sgn, y, z0 + P.T, half - 10.0))
    # lip bolts, top deck down through the K2 lips
    for sgn in (1, -1):
        for y in P.PLATE_BOLT_Y:
            out.append(("v", sgn, y, P.Z_TOP, P.W_TOP / 2 - 10.0))
    # rear-panel bolts: 2 per side per course, through the plate into the panel
    ypanel = -P.D_OVER / 2 + P.T + P.PANEL_CLEAR_Y + 10.0
    wpanel = P.INTERIOR_W - 2 * P.PAINT_CLR
    for (z0, z1) in ((P.Z_BASE, P.Z_MID - P.T), (P.Z_MID, P.Z_TOP - P.T)):
        for sgn in (1, -1):
            for z in (z0 + 2 * T + 90.0, z1 - 2 * T - 90.0):
                out.append(("hp", sgn, ypanel, z, (wpanel / 2 - T,
                                                   P.INTERIOR_W / 2 + T)))
    return out


if __name__ == "__main__":
    for pid, p in build().items():
        for i, s in enumerate(p["solids"]):
            bb = s.BoundingBox()
            print(f"{pid:5s} {p['name']:18s} #{i+1} valid={s.isValid()} "
                  f"vol={s.Volume():9.0f} bbox={bb.xlen:6.1f}{bb.ylen:6.1f}{bb.zlen:6.1f}")
    print(len(bolt_list()), "bolts in the list")
