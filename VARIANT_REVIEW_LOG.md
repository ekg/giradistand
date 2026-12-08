# Variant review log — A / B / C / D

Second independent adversarial review (of the four **variants**; the parent package was
reviewed earlier, see `docs/11_review_log.md`). Findings are listed with status.
**This review's limitation first:** the reviewer had no shell, so every finding is from
source reading and hand arithmetic. I re-ran the executable checks myself and confirmed
each critical finding geometrically before fixing it.

Overall verdict from the reviewer: **BLOCK** for all four as quote- or
fabrication-ready artifacts. That verdict was accepted; the status labels on all four
READMEs were downgraded, and the unchanged items are named below rather than papered over.

---

## Critical findings

| # | finding | status |
|---|---|---|
| **C1** | **A, C and the parent: the base tray's six button heads sit inside the tray's own skirt pocket** — a hex key cannot reach them with the stand upright, and step 3 assembled upright was impossible. The earlier review's R1 fix moved the trap from the nut to the head rather than removing it. | **FIXED for A, C and the parent by assembly order**, not by parts: the base-tray stage is now assembled **inverted** (pocket opening toward the assembler), verified: the heads are 7–12 mm inside a 30 mm pocket and a hex key reaches them from above. Steps rewritten in `docs/05` §3–4 and noted in A/C `docs/NOTES.md`. *Residual:* the finished stand's heads are only reachable through a 12 mm gap under the front skirt — fine, because they are only ever driven once, before the stand is turned over. |
| **C2** | **A, C: racking criterion R1 (≤ 2.0 mm at 100 N) is breached** — the 305 mm speaker bay gives 2.67 mm, and `calc/racking.py` printed `-> PASS` from a **hard-coded string**. | **FIXED in reporting, OPEN in design.** The verdict is now computed and the breach stated: `(305/190)³ = 4.1×` the parent's drift. The tall open bay needs a lateral element (a rear diagonal, one part, ~2 bolts a side) before it can be called adequate. **This is the single most important open item on A and C.** |
| **C3** | **D: the course feet were folded outward, so neither course was bolted to the deck below** — verified: K1's plate bbox was x 288…318 (foot in air). | **FIXED.** Feet turn inward (x 258…288 for K1); one hole formula shared by part, deck, flat pattern and bolt list; verified by re-running `cad/check.py`. |
| **C4** | **D: no vertical joint existed at all** — the foot-bolt holes were 15 mm inboard of feet that were outboard, and the six bolts that carry the mid deck were missing from `bolt_list()` while six air-bolts and six duplicates were checked. | **FIXED.** `bolt_list()` is now derived from the joints that exist: 6 horizontal deck-flange→plate, 8 foot, 6 lip, **8 rear-panel** = **28 bolts**, and `out/cad_checks.md` §3 shows 0.000 mm³ for all 28. |
| **C5** | **D: the rear panels were attached to nothing and their 4 holes were cut on the wrong axis** (0 cylindrical faces in the STEP). | **FIXED.** D3 is now a C-channel with 20 mm forward flanges (a flat plate cannot be bolted at all — the bolt would enter its 1.88 mm edge), width corrected to 575.4 mm, holes cut through the flanges, and 8 panel bolts added. |
| **C6** | **D: the lying-down arrangement had 0.000 mm clearance to the course plates** while the report claimed +42 mm. | **FIXED.** `SPK_X_L` double-counted a 6 mm term; now 6 mm clear each side (speaker face 282 vs plate 288), and the pads are clamped inboard of the course feet. |
| **C7** | **B: the README claimed verification that does not exist** — no `check.py`, no `export_verification.*`, and `export.py` never reads a DXF. | **FIXED (claims withdrawn).** B's README now says what was actually run and marks the DXF/feature verification as not performed. |
| **C8** | **B: the DXFs cannot produce the modelled parts** — slots without dogbones, and P4 written as a 70 × 55 plate whose two holes merge into one. | **OPEN.** P4 is documented as unusable and B is labelled not-checked. Rebuilding the strap is the next action. |
| **C9** | **A: the strap hole is missing from the P2 flat pattern** and the check certified `holes=0`; P2 is one part number whose two pieces are not identical. | **OPEN.** Needs two part numbers (P2T with the hole, P2M without) and a flat-vs-folded feature check. |
| **C10** | **No DXF-vs-STEP feature comparison exists** in any package, so flat/formed drift is invisible — both known regressions are of this class. | **OPEN.** The fix is per-part hole/slot count and position, bend count and developed length; not yet written. |

## Major findings

| # | finding | status |
|---|---|---|
| M1 | README numbers in A, B, C and D are the **parent's**, not the variant's (deflections, racking, tip forces, margins) | **FIXED by removing the duplicated numbers** — each README now points at its own `out/calc_report.md` instead of restating values it cannot keep in sync |
| M2 | C's `docs/NOTES.md` isolator coordinates are wrong by 47 mm in x for the upright layout and place two pads outside the cabinets for the lying layout | **OPEN** — the coordinates must be printed from the model, not hand-typed; flagged in the file |
| M3 | A's `docs/NOTES.md` isolator instructions contradict `pad_points()` (one pad 18 mm off) | **OPEN**, same remedy |
| M4 | D's `check_configs.py` never modelled configuration B — it swapped labels only, so "both configurations pass" could not fail | **OPEN** — needs each order's plate z-ranges rebuilt from the order |
| M5 | D's stale widths are baked into part names, BOM and calc labels (566/526 vs 576/546) | **PARTLY FIXED** (params docstring, export part names); BOM/calc labels still stale |
| M6 | D's racking model uses the record course height for a force at the top of an 800 mm stand, and labels the rear panel's shear as "plate shear" | **OPEN** — with the panel now bolted, the panel is the legitimate X path; the numbers need recomputing |
| M7 | B: A1 row fails its own ≥ 20 mm criterion (15 mm real margins); stability is 90/49 N against a 60 N criterion; the "pinned" racking model is actually fixed-at-each-shelf; the BOM's isolators are a different product (6 mm pads) from the model's (24 mm) | **OPEN** — B's claims are downgraded; these need fixing before it is more than a concept |
| M8 | A/B: three-pad support and toe-in swing are proxies (pad centres computed for a documented triangle, not a measured cabinet) | **OPEN** — correctly labelled `partial`/`unknown` in `COVERAGE.md` |
| M9 | Reference to "acoustic centres 329 mm" is a bounding-box spacing, not an acoustic centre | **OPEN** — wording fixed where quoted; the toe-in is a fit constraint, not an acoustic derivation |

## Minor / nitpick

Dead code, stale section numbering, a tautological TT-feet test, a sign error in the
cover-clearance line, `x_from_shoulder` published as a "clearance" when it is a centre
offset, and pad-count text drifting between 3/4/6/8 in different documents: **recorded,
mostly not yet fixed**. `COVERAGE.md` is the authoritative list of what is and is not
watched, and it now grades these as `partial`/`unknown` rather than `checked`.

---

## What this review changed about the packages

1. **Status labels downgraded** in all four READMEs: none of them claims to be
   "dimensionally checked" with unchecked flat patterns and an unbraced tall bay.
2. **`COVERAGE.md` added** at the repo root: every package graded
   checked / partial / unknown / unwatched with the remedy per row.
3. **D's lower stack is now actually bolted** (28 derived fasteners), which was the
   defect that made it unsafe to build.
4. **A, C and the parent's base-tray stage is now assemblable** by assembling it
   inverted — a documentation fix that removes a defect no CAD check could see.
5. **Numbers were removed from the READMEs** rather than corrected: the artifacts are
   the source of truth, and hand-copied numbers drifted in every variant.

The reviewer's closing judgement is quoted here because it is right: *"the CAD check
certifies 20 bolts that clamp nothing and omits the 6 that carry the stand"* — a check
whose failure set does not intersect the objective. That is the same lesson the parent's
review taught, and it took a second review to find it again in new code.
