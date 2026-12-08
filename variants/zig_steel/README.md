# Variant D — "Ziggurat": modular course stack, union bay, taller

**609.8 × 400 × 800.8 mm. 7 part numbers / 10 pieces of 1.88 mm CRS,
20 bends, ≈US$633 estimated. Revision Z0.9 — provisional, checked in CAD and
analytically, not built, not quoted.**

Three asks, one design: the **union speaker bay**, **60 mm taller** than the
dual-mode variant, and a **modular stack of courses** that comes apart and goes
back together in a different order.

> **Second independent review — status downgraded.** A review of the four variants
> found defects that this README previously overclaimed through, including an
> unbuildable base-tray fastener stage (now fixed by assembly order) and an unbraced
> tall speaker bay that exceeds the racking criterion (open). See
> `../../VARIANT_REVIEW_LOG.md` and `../../COVERAGE.md`; the numbers live in
> `out/calc_report.md` and `out/cad_checks.md`, not here.

## What "ziggurat blocks" turned into, and why

The brief's own constraints decided the architecture. Three of them collide with
a naive stack of interlocking boxes:

**C1 — a one-piece open box module cannot be made above ~196 mm.**
A box module's blank grows by twice the wall height in the narrow direction:
`blank X = 566 + 2H`. SendCutSend's flat-part limit is 762 mm, so `H <= 98 mm`
for a 566-wide box with two side walls, or `H <= 196 mm` for a deck with one side
wall and one back wall. The record level needs 400 mm and the speaker level needs
327 mm, so **the box cannot be one part**. → The module becomes a **deck plus two
course plates**, each a small, cheap flat part. That is what is built here.

**C2 — the turntable needs the largest platform, so a setback massing puts the
widest element on top.** A classic ziggurat narrows upward; the turntable (452 ×
352) needs a 546-wide deck with margins. → The steps run **the only direction the
equipment allows**: the widest deck at the bottom (606), 576 in the middle (the
union speaker bay), 546 at the top (the turntable). Steps of 15 mm per side, and
they are real: each deck's edge overhangs the course below by 15 mm.

**C3 — a deck's down-flange collides with any inward support lip.** The top deck
cannot sit on a lip if its flange hangs down into it. → The top deck is folded
with its flanges **up** (a shallow tray), so its plate rests on the course lips
and its upstand forms a 30 mm lip around the turntable — which also means nothing
can slide off the top.

Two further rules come out of the modularity and are documented rather than
discovered later:

**M4 — decks may only be stacked in non-increasing width.** A wider deck on a
narrower one has nothing to bear on. The two documented configurations obey it.

**M5 — every nut is reachable.** The course plates' feet turn **inward** and are
bolted down into the deck below, with the nut inside the course below (open
front); the top deck bolts down through the course lips with the nut inside the
speaker bay. No nut is ever trapped.

## Dimensions

| item | mm |
|---|---|
| overall | 609.8 × 400.0 × 800.8 |
| turntable surface / plinth top | 800.8 / 942.4 |
| decks (interior width), bottom → top | 606 / 576 / 546 |
| record bay | 606 × 393.8 × 398.1 |
| speaker bay (union) | 576 × 400 × 365 |
| speaker pair, upright / lying | 281.9 / 534 — both fit |
| speaker centres, upright / lying | 435 / 309 |
| turntable margins | 47 / 24 |
| support polygon (feet) | 538 × 366 |

Height chain: 32 (glides) + 400 (record course) + 1.88 + 365 (speaker course,
305 needed + 60 of air = "a bit taller") + 1.88 = 800.8.

## Parts

| id | part | qty | notes |
|---|---|---|---|
| D1A | deck 606 | 1 | 4 down-flanges, 4 foot holes, 4 foot-bolt holes |
| D1B | deck 576 | 1 | 4 down-flanges, 4 foot-bolt holes |
| D1C | deck 546 | 1 | flanges **up**, strap hole, 6 lip-bolt holes |
| D2K1 | course plate 400 | 2 | 400 × 400 plate + 30 mm inward foot, 3 slots |
| D2K2 | course plate 365 | 2 | + 40 mm inward lip for the top deck |
| D3 | rear panel | 2 | flat diaphragm, one per course |
| D4 | wall strap | 1 | anti-tip |
| — | M5 × 12 + flanged locknut | 20 | head inboard, nut outboard |
| — | M6 glides + locknuts | 4 | |

## What is verified

* `out/cad_checks.md` — **all checks pass**: 0 mm³ between every part pair; 0 mm³
  between the structure and the turntable, both speaker arrangements, both
  isolator layouts and the crate; all 20 bolts clear every part and every
  equipment envelope; the crate slides out with no interference at 50 mm steps;
  every clearance positive (record bay +25.5 mm depth, speaker bay +42 mm on the
  lying pair, turntable +94 × 48 mm).
* `out/export_verification.md` — 7 STEP files re-imported: 1 solid each,
  identical bounding boxes, 0.0000 % volume difference; 7 DXF flat patterns with
  correct extents. **All exports verified.**
* `out/calc_report.md` — decks 0.25–2.06 mm deflection (limits 1.5 / 2.5),
  σ ≤ 42.9 MPa against a 102.5 MPa limit, racking 0.001–0.005 mm at 100 N (the
  course plates are loaded **in plane** as shear panels), tip force 115 N loaded /
  73 N with the records out. Section 4 of that report is the constraint table
  (C1–C3, M4–M5) above, in the same words the design was driven by.
* `out/drawings/S1_GA-01Z_assembly.png` + `.pdf` — the A2 assembly sheet: front and
  side elevations (near plates removed), plan, the 610 / 576 / 546 dimension chain
  and the ziggurat notes. **Generated from the same geometry as the DXF/STEP**, so
  the sheet and the files cannot drift.
* `out/renders/` — 14 views, including both speaker arrangements.
* `out/cad_checks_configs.md` — **both documented course orders checked with the same
  ten parts**: `A` as built (record course below, speaker course above) and `B`
  browse-first (swapped). Both pass with 0.000 mm³ part-to-part and equipment
  interference, and every clearance positive in each order (crate 576 × 394 × 398
  in B, speaker bay 606 × 365 in B). The overall height is identical in both
  (365 + 400 = 400 + 365), so the turntable stays at 800.8 mm either way.
* `out/bom.csv`, `out/cost_model.md` — 7 part numbers, 10 pieces, 20 bends,
  1.92 m² of sheet, **$633 estimate** ($345 of it fabrication).

## What is not verified

No build, no supplier quote, no independent review of this variant, no acoustic
test. The two configurations are **both** CAD-checked (`out/cad_checks_configs.md`,
cited above). They are: (A) records / speakers / turntable as built, and (B) swap the
record and speaker courses — the browse-first layout, crate at hip height, which
M4 permits because 606 ≥ 576.

## Cost note

Modularity costs money here: 7 part numbers and 20 bends take the estimate to
**$633**, against $525 for the dual-mode variant and $518 for the parent. The
extra $110 buys the ability to re-order and extend the stack, and nothing else.
If that ability matters less than the money, the dual-mode variant is the better
buy.
