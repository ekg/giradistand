# Variant D (coursed ziggurat) - calculations

Generated 2026-11-30 by `calc/run_all.py`.

## 0. Basis

| item | value |
|---|---|
| material | CRS 1.88 mm (0.074 in) |
| E / nu / fy | 200000 MPa / 0.3 / 205 MPa |
| payloads (assumptions) | 15 kg top, 10 kg speaker deck, 40 kg record deck |
| deck span used | clear span between the course plates (= the bay width) |

## 1. Deck bending (grillage FE, span = bay width)

| deck | span x depth | load case | deflection | sigma | SF vs fy |
|---|---|---|---|---|---|
| TT deck (526) | 546 x 400 | 15 kg on 4 feet | 0.27 mm | 13.7 MPa | 15.0 |
| TT deck | as above | 15 kg uniform | 0.69 mm | 16.8 MPa | 12.2 |
| speaker deck (566) | 576 x 400 | 10 kg upright, 3 pads per speaker | 0.25 mm | 15.6 MPa | 13.2 |
| speaker deck (566) | 576 x 400 | 10 kg lying down, 4 pads per speaker | 0.50 mm | 10.9 MPa | 18.8 |
| record deck (606) | 606 x 400 | 40 kg on crate corners | 0.36 mm | 21.8 MPa | 9.4 |
| record deck | as above | 40 kg uniform | 2.06 mm | 42.9 MPa | 4.8 |

Limits: 1.5 mm top/middle, 2.5 mm record deck, sigma <= fy/2 = 102.5 MPa.

## 2. Racking

Two course plates per course act as the side shear panels; each rear panel is a diaphragm. Plate I (out of plane) = 221 mm4, but the plates are loaded **in plane** (shear), so drift is governed by G*4*A/h:

| direction | mechanism | drift at 100 N | criterion | result |
|---|---|---|---|---|
| front-to-back (Y) | plate shear + rear diaphragm | 0.0003 mm | 2.0 mm | PASS |
| side-to-side (X) | plate shear + rear diaphragm | 0.0004 mm | 2.0 mm | PASS |

Both directions pass by an enormous margin: a 1.88 mm plate loaded in plane is a shear panel, and the courses are 400/365 mm tall. The bolted connections add clearance take-up of at most 0.25 mm, still far inside the criterion.

## 3. Stability

| case | mass (kg) | CoM (z) | tip force at 900 mm front/rear | side |
|---|---|---|---|---|
| loaded | 65.6 | 410 | 142 N | 192 N |
| records removed | 43.6 | 510 | 93 N | 128 N |
| stand only | 28.6 | 400 | 63 N | 84 N |

Support polygon 538 x 366 mm. The base deck is the widest in the stack, which is the point of a ziggurat: the restoring lever grows exactly where the mass is.

## 4. Modular constraints, and how the design resolves them

| # | constraint | consequence if ignored | resolution |
|---|---|---|---|
| M1 | a one-piece open box module cannot be taller than ~196 mm at 566 wide (SCS flat-part limit 762 mm: the blank grows by 2x the wall height) | the 'box' idea needs 400 mm walls -> not manufacturable | course modules: deck + two plates, both small flat parts |
| M2 | the turntable needs the largest platform, so a setback massing puts the widest part on top | top-heavy, and the top deck would cantilever off a narrower module | decks step only where the equipment allows: 606 / 566 / 526, i.e. the widest at the bottom |
| M3 | a deck's down-flange collides with any inward support lip | the top deck cannot sit on a lip | top deck built with UP-turned flanges (a shallow tray) so its plate rests on the lip |
| M4 | stacked modules may not increase in width upward, or the upper module has nothing to bear on | rearranging produces an unstable stack | documented rule: decks are used in non-increasing width; the two documented configurations obey it |
| M5 | bolted interfaces need access from both faces | a nut trapped inside a closed box | every nut is on an outside face or reachable through the open front of the course below |
| M6 | racking without continuous side slabs | a mechanism | each course keeps two in-plane shear plates + a rear diaphragm |
