"""Variant D exports: STEP per part, DXF flat patterns, nest, verification."""

import os, sys
import cadquery as cq
import ezdxf
from ezdxf import units

_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _here)
import params as P
import model as M

OUT = os.path.join(os.path.dirname(_here), "out")
T = P.T
BD = P.BEND = P.MATERIAL["bend_deduction_90"]
SHORT = {"D1A": "D1A_DECK_606", "D1B": "D1B_DECK_566", "D1C": "D1C_DECK_526",
         "D2K1": "D2K1_COURSE_PLATE_400", "D2K2": "D2K2_COURSE_PLATE_365",
         "D3": "D3_REAR_PANEL", "D4": "D4_WALL_STRAP"}


def deck_flat(width, foot_holes=False, strap_hole=False, foot_bolts=None):
    body, spec = M.make_deck(width, 500.0, foot_holes=foot_holes,
                             strap_hole=strap_hole, foot_bolt_out=foot_bolts)
    from sheetmetal import tray_flat_lines
    outline, bends = tray_flat_lines(spec)
    xs = [p[0] for p in outline]
    ys = [p[1] for p in outline]
    dx, dy = -min(xs), -min(ys)
    outline = [(x + dx, y + dy) for (x, y) in outline]
    bends = [[(x + dx, y + dy) for (x, y) in bl] for bl in bends]
    wf = width + 2 * (P.FLANGE - BD)
    df = P.D_OVER + 2 * (P.FLANGE - BD)
    holes, slots = [], []
    for y in P.PLATE_BOLT_Y:
        xo = P.FLANGE - P.TRAY_SLOT_DROP
        slots.append((xo, df / 2 + y, 6.8, P.TRAY_SLOT[0]))          # long axis X
        slots.append((wf - xo, df / 2 + y, 6.8, P.TRAY_SLOT[0]))
    if foot_holes:
        for sx in (1, -1):
            for sy in (1, -1):
                holes.append((wf / 2 + sx * P.FOOT_X, df / 2 + sy * P.FOOT_Y,
                              P.FOOT["clearance"]))
    if foot_bolts is not None:
        for sx in (1, -1):
            for y in (-120.0, 120.0):
                xb = P.INTERIOR_W / 2 + 5.0 if foot_bolts else \
                    P.INTERIOR_W / 2 - 15.0
                holes.append((wf / 2 + sx * xb, df / 2 + y, P.BOLT["clearance"]))
    if strap_hole:
        holes.append((wf / 2 + P.STRAP_HOLE["x"], df / 2 + P.STRAP_HOLE["y"],
                      P.STRAP_HOLE["d"]))
    return outline, holes, slots, bends


def plate_flat(H, foot_out=True, foot=20.0, lip=0.0, bay_w=None):
    """Unfolded course plate: 400 wide, legs H + foot (+ lip) less bend deductions."""
    L = H + foot + (lip if lip else 0.0) - (2 * BD if lip else BD)
    outline = [(0, 0), (P.D_OVER, 0), (P.D_OVER, L), (0, L)]
    bends = [[(0, foot - BD / 2), (P.D_OVER, foot - BD / 2)]]
    if lip:
        bends.append([(0, foot + H - BD / 2 - BD / 2), (P.D_OVER, foot + H - BD / 2 - BD / 2)])
    holes, slots = [], []
    bay = bay_w if bay_w is not None else P.INTERIOR_W
    if foot_out:
        for y in P.PLATE_BOLT_Y:
            slots.append((P.D_OVER / 2 + y, H - P.TRAY_SLOT_DROP + foot, 6.8, 5.5))
    else:
        for y in P.PLATE_BOLT_Y:
            holes.append((P.D_OVER / 2 + y, L - lip / 2, P.BOLT["clearance"]))
    for y in (-120.0, 120.0):
        holes.append((P.D_OVER / 2 + y, foot / 2, P.BOLT["clearance"]))
    return outline, holes, slots, bends


def panel_flat(wpanel, h, z0=0.0, z1=0.0):
    holes = []
    for sx in (1, -1):
        for z in (90.0, h - 90.0):
            holes.append((wpanel / 2 + sx * (wpanel / 2 - 12.0), z,
                          P.BOLT["clearance"] / 2))
    return ([(0, 0), (wpanel, 0), (wpanel, h), (0, h)], holes, [], [])


def strap_flat():
    w, foot, riser, wall = P.STRAP["w"], P.STRAP["foot"], P.STRAP["riser"], P.STRAP["wall"]
    L = foot + riser + wall
    return ([(0, 0), (w, 0), (w, L), (0, L)],
            [(w / 2, foot + riser + wall / 2, 3.3)],
            [(w / 2, 60.0, 6.6, P.STRAP["slot"])],
            [[(0, foot - BD / 2), (w, foot - BD / 2)],
             [(0, foot + riser - BD / 2), (w, foot + riser - BD / 2)]])


def add_shape(msp, x, y, outline, holes, slots, layer="CUT"):
    msp.add_lwpolyline([(x + u, y + v) for (u, v) in outline], close=True,
                       dxfattribs={"layer": layer})
    for (u, v, r) in holes:
        msp.add_circle((x + u, y + v), r, dxfattribs={"layer": layer})
    for (u, v, w, hgt) in slots:
        cx = max(w / 2 - hgt / 2, 0.0)
        if w >= hgt:
            r = hgt / 2
            msp.add_lwpolyline([(x + u - cx, y + v - r), (x + u + cx, y + v - r)],
                               close=False, dxfattribs={"layer": layer})
            msp.add_arc((x + u + cx, y + v), r, 270, 90, dxfattribs={"layer": layer})
            msp.add_lwpolyline([(x + u + cx, y + v + r), (x + u - cx, y + v + r)],
                               close=False, dxfattribs={"layer": layer})
            msp.add_arc((x + u - cx, y + v), r, 90, 270, dxfattribs={"layer": layer})
        else:
            r = w / 2
            cy = max(hgt / 2 - r, 0.0)
            msp.add_lwpolyline([(x + u + r, y + v - cy), (x + u + r, y + v + cy)],
                               close=False, dxfattribs={"layer": layer})
            msp.add_arc((x + u, y + v + cy), r, 0, 180, dxfattribs={"layer": layer})
            msp.add_lwpolyline([(x + u - r, y + v + cy), (x + u - r, y + v - cy)],
                               close=False, dxfattribs={"layer": layer})
            msp.add_arc((x + u, y + v - cy), r, 180, 360, dxfattribs={"layer": layer})


def export_all():
    parts = M.build()
    os.makedirs(os.path.join(OUT, "step"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "dxf"), exist_ok=True)
    geo = {}
    for pid in ("D1A", "D1B", "D1C"):
        w = {"D1A": P.W_BASE, "D1B": P.W_MID, "D1C": P.W_TOP}[pid]
        geo[pid] = deck_flat(w, foot_holes=(pid == "D1A"),
                             strap_hole=(pid == "D1C"),
                             foot_bolts=(True if pid in ("D1A",) else
                                         (False if pid == "D1B" else None)))
    geo["D2K1"] = plate_flat(P.Z_MID - T - P.Z_BASE, foot_out=True)
    geo["D2K2"] = plate_flat(P.Z_TOP - T - P.Z_MID, foot_out=False, lip=20.0)
    geo["D3"] = panel_flat(P.INTERIOR_W - 2 * T - 2 * P.PAINT_CLR,
                           (P.Z_MID - T - P.Z_BASE) - 2 * T)
    geo["D4"] = strap_flat()
    for pid in ("D1A", "D1B", "D1C", "D2K1", "D2K2", "D3", "D4"):
        body = parts[pid]["solids"][0]
        bb = body.BoundingBox()
        tidy = body.translate(cq.Vector(-(bb.xmin + bb.xmax) / 2,
                                        -(bb.ymin + bb.ymax) / 2, -bb.zmin))
        cq.exporters.export(tidy, os.path.join(OUT, "step", SHORT[pid] + ".step"), "STEP")
        geo[pid] = dict(flat=geo[pid], step=SHORT[pid] + ".step",
                        qty=len(parts[pid]["solids"]))
    comp = cq.Compound.makeCompound([s for pid in
                                     ("D1A", "D1B", "D1C", "D2K1", "D2K2", "D3")
                                     for s in parts[pid]["solids"]])
    cq.exporters.export(comp, os.path.join(OUT, "step", "assembly.step"), "STEP")
    # one DXF per part
    for pid, g in geo.items():
        doc = ezdxf.new("R2000", setup=True)
        doc.units = units.MM
        doc.header["$INSUNITS"] = 4
        doc.layers.add("CUT", color=7)
        doc.layers.add("BEND", color=1)
        msp = doc.modelspace()
        outline, holes, slots, bends = g["flat"]
        add_shape(msp, 0, 0, outline, holes, slots)
        for bl in bends:
            msp.add_lwpolyline(bl, close=False, dxfattribs={"layer": "BEND"})
        g["dxf"] = os.path.join(OUT, "dxf", SHORT[pid] + ".dxf")
        doc.saveas(g["dxf"])
    return geo, parts


def verify(geo, parts):
    L = ["## Export verification", "",
         "| part | solids | bbox STEP | bbox model | volume delta | DXF extents | ok |",
         "|---|---|---|---|---|---|---|"]
    ok_all = True
    for pid, g in geo.items():
        src = parts[pid]["solids"][0]
        imp = cq.importers.importStep(os.path.join(OUT, "step", g["step"]))
        sols = imp.solids().vals()
        vs = sum(s.Volume() for s in sols)
        vm = src.Volume()
        bb = sols[0].BoundingBox()
        bm = src.BoundingBox()
        dims = sorted(round(v, 2) for v in (bb.xlen, bb.ylen, bb.zlen))
        dm = sorted(round(v, 2) for v in (bm.xlen, bm.ylen, bm.zlen))
        doc = ezdxf.readfile(g["dxf"])
        msp = doc.modelspace()
        pts = []
        for e in msp:
            if e.dxftype() == "LWPOLYLINE":
                pts += [(p[0], p[1]) for p in e.get_points()]
            elif e.dxftype() == "CIRCLE":
                pts += [(e.dxf.center[0] - e.dxf.radius, e.dxf.center[1])]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        good = (len(sols) == 1 and dims == dm and
                abs(vs - vm) / vm < 1e-6 and min(xs) >= -0.01 and min(ys) >= -0.01)
        ok_all = ok_all and good
        L.append(f"| {pid} | {len(sols)} | {dims} | {dm} | {100*(vs-vm)/vm:+.4f} % | "
                 f"{max(xs)-min(xs):.1f} x {max(ys)-min(ys):.1f} | "
                 f"{'PASS' if good else 'FAIL'} |")
    L += ["", f"Overall: {'ALL EXPORTS VERIFIED' if ok_all else 'ITEMS FLAGGED'}"]
    return "\n".join(L), ok_all


if __name__ == "__main__":
    geo, parts = export_all()
    txt, ok = verify(geo, parts)
    with open(os.path.join(OUT, "export_verification.md"), "w") as f:
        f.write("# Variant D export verification\n\n" + txt + "\n")
    print(txt)
