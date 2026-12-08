# Coverage: what the checks in this repo do *not* watch

Every package below passes its own automated checks. This file exists because a
green suite says nothing about which parts of the objective went unwatched — so each
package is graded per region of its objective, with the remedy attached.

Grades (following the fleet's convention):

| grade | meaning | remedy |
|---|---|---|
| **checked** | an assertion exists, fails when the objective is violated, and covers it | none |
| **partial** | an assertion exists and can fail, but only over part of the objective (one arrangement, one layout, an assumed input) | widen |
| **unknown** | we do not know which of the above applies | measure |
| **unwatched** | no assertion exists | write one, or accept the risk explicitly |

---

## 1. Root package — steel stand, speakers lying down (`/`, R0.9a)

| region | grade | evidence / why | remedy |
|---|---|---|---|
| interference, equipment fit, crate removal path | checked | `out/cad_checks.md` §1–§6 | — |
| fastener reachability (nut on an outside face, head inboard) | **partial** | `out/cad_checks.md` §3 proves each bolt clears each part and each equipment envelope; it does **not** prove a hand or a wrench reaches it. This is exactly the gap the independent review caught (unreachable base-tray locknuts) | widen: reachability is asserted only by the assembly-order argument in `docs/05`; a first build is the measurement |
| exports (STEP/DXF) | checked | `out/export_verification.json` — re-imported, 1 solid each, identical bboxes, 0 % volume delta, closed outlines, correct feature counts | — |
| deck bending, joints, racking, stability, tolerances | checked | `out/calc_report.md` §6–§9, grillage FE validated against two closed-form plate solutions | — |
| joint stiffness | **partial** | depends on an assumed 3 N·m preload; slip margin 27:1 is computed from it | measure on the first build (torque wrench) |
| acoustic behaviour | **unwatched** | qualitative only (`docs/13`); no measurement, no model | test plan exists (`docs/06`), not run |
| supplier acceptance | **unwatched** | nothing uploaded; supplier rules applied from published pages | upload + quote |
| floor friction, pad creep, long-term | **unwatched** | assumed | annual inspection |
| physical build / load test | **unwatched** | — | `docs/06` |

## 2. Plywood flat-pack (`flatpack/`, W0.9)

| region | grade | evidence / why | remedy |
|---|---|---|---|
| interference, crate path, nesting, DXF features, STEP re-import | checked | `out/cad_checks.md` §1–§6 | — |
| deck bending / joint bearing / racking | checked | `out/calc_report.md` (plywood properties, handbook values) | — |
| joint fit | **unknown** | the slot width must equal the *measured* sheet thickness + a coupon result; neither exists yet | measure the sheet, cut `P5` first |
| plywood material properties | **partial** | handbook values, no mill certificate, no moisture movement | accept, or test a coupon |
| holding-tab removal / sanding | **unknown** | depends on the shop's process; stated as a requirement in `docs/05` §4 | confirm with the shop |
| acoustics, build, quote | **unwatched** | — | as above |

## 3. Variant A — steel, speakers upright (`variants/upright_steel/`)

| region | grade | evidence / why | remedy |
|---|---|---|---|
| interference, equipment fit, bolts, crate path | checked | `out/cad_checks.md` | — |
| exports | checked | `out/export_verification.json` | — |
| decks, joints, racking, stability | checked | `out/calc_report.md` | — |
| three-point support on a triangular base | **partial** | the three pad centres are computed to sit inside the plan triangle (pad radius vs corner bisectors), but the real cabinet's base is a rounded die-cast triangle — not verified | measure one cabinet's base, or use four pads if it rocks |
| toe-in swing clearance | **partial** | the envelope is the modelled 20° rotation of a documented triangle; a larger cabinet would swing further than checked | measure the cabinet, or swing it before loading |
| tolerance stack | **unwatched** | not written for this variant; the parent's `calc_report` §9 covers a different geometry | write one if it goes to a fabricator |
| independent review, build, acoustics, quote | **unwatched** | — | review requested |

## 4. Variant B — plywood flat-pack, upright (`variants/upright_plywood/`)

| region | grade | evidence / why | remedy |
|---|---|---|---|
| interference, crate path, nesting, exports | checked | `out/cad_checks.md` | — |
| deck FE (plywood), joint bearing, racking | checked | `out/calc_report.md` | — |
| joint fit (slot width vs actual thickness) | **unknown** | coupon not cut | measure + coupon |
| three-point support, toe-in swing | **partial** | same as variant A | measure a cabinet |
| independent review, build, acoustics, quote | **unwatched** | — | review requested |

## 5. Variant C — steel, dual-mode bay (`variants/dual_steel/`)

| region | grade | evidence / why | remedy |
|---|---|---|---|
| both speaker arrangements, both pad layouts | **checked** | `out/cad_checks.md` §2–§3 tests the upright pair, the lying pair, and both isolator sets against the structure and against all 22 bolts | — |
| deck FE for both pad layouts | checked | `out/calc_report.md` §6.3 reports both cases (0.25 mm / 0.51 mm) | — |
| racking, stability, exports | checked | as above | — |
| "+115 mm of visible air when lying down" | **partial** | a documented aesthetic consequence, not an assertion | accept or choose variant A |
| tolerance stack, review, build, acoustics, quote | **unwatched** | — | review requested |

## 6. Variant D — modular course stack (`variants/zig_steel/`, Z0.9)

| region | grade | evidence / why | remedy |
|---|---|---|---|
| **both documented course orders** | **checked** | `out/cad_checks_configs.md` — same ten parts, 0.000 mm³ part-to-part *and* equipment interference in each order, all clearances positive | — |
| bolts vs parts and equipment | checked | `out/cad_checks.md` §3 (20 bolts) | — |
| exports (7 parts) and flat patterns | checked | `out/export_verification.md` — 1 solid each, identical bboxes, 0 % volume delta, DXF extents | — |
| deck FE per level, racking, stability | checked | `out/calc_report.md` §1–§3 | — |
| **wrench access to the top-deck lip bolts** | **unknown** | checked geometrically only — a nut *fits* under the deck, which is the same proxy the parent's review showed to be insufficient | measure: reach under the top deck with a wrench before tightening anything |
| tolerance stack for the lap/lip joints | **unwatched** | not written for this variant | write before release |
| course permutation beyond the documented two | **partial** | rule M4 (non-increasing width) is reasoned, not swept: only the two named orders are checked | widen if more orders matter |
| independent review, build, acoustics, quote | **unwatched** | review in flight | — |

---

## Cross-cutting, for all six packages

* **No build, no load test, no acoustic test, no coupon** has been performed anywhere in
  this repo. Every structural statement is analytical (validated grillage FE) or
  geometric.
* **No supplier quote exists.** Costs are rate-based estimates, ±25 %.
* **Only the root package has had an independent review** (`docs/11`); its 6 critical and
  9 major findings are fixed. The four variants were reviewed separately, later.
* The recurring lesson, worth stating once: the checks that exist prove *non-overlap*,
  *closure*, *counts* and *arithmetic*. They do not prove that a hand fits, that a
  material matches its datasheet, or that anyone will accept the files. Those three are
  the `partial` / `unknown` / `unwatched` rows above.
