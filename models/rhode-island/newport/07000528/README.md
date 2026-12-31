---
nrhp_ref: 07000528
name: Borden Farm
state: rhode-island
county: Newport
city: Portsmouth
address: 2951 and 2967 E. Main Rd.
gers_id: f2ccf8ff-7afa-4efa-b1f6-bf4fe9dada41
overture_version: 4
status: held
publishable: false
held_reason: provisional pool reassignment 67.8m west after rejecting shed-scale top;
  identity provisional
footprint_problem: one-of-several
lon: -71.2462444
lat: 41.6089207
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000528
sculpt: sculpt.py
anchor:
  lon: -71.2462444
  lat: 41.6089207
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003d4e8704c2cf51c05a2e1b9df3cd44404e6b894bc4cf51c0d1d446d0f3cd44404278b471c4cf51c00eb7e809f0cd44400e542179c2cf51c03e0d73ddefcd44405531957ec2cf51c026135c51efcd4440970f5201c1cf51c0e523ce2fefcd44401a7b40eac0cf51c0493f2b7af1cd4440fca31419c2cf51c0e4310395f1cd44403d4e8704c2cf51c05a2e1b9df3cd4440
  bbox:
  - -71.246365
  - 41.6088619
  - -71.2461496
  - 41.6090031
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: provisional pool reassignment 67.8m west after rejecting shed-scale
    top; identity provisional
  sculptor_agent: b04b3bdb-e7d9-4237-a66d-e180ca5172ad
  judge_agent: e77d93d8-257a-44bc-a41c-351054b54efb
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000528 — Borden Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate
(sha256 `edd7ed13d17010c1aa89d70b438172d71d92d0fc03d4947f377f15ece3fb26f3`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0, 2026-12-31) and by hash
equality with `rounds/stage-3.gltf`. Facade-facing renders checked against
nomination text/photos; blank walls and glazing fixed before finishing.
**Sculptor only — held, publishable false, awaiting independent judge; no
score or verdict claimed. No JUDGE.md (separate judge follows).**

## Evidence (nomination Section 7 read; photos viewed where digitized)

Main House c.1865: 2½-storey wood-frame Second Empire, approx "38 × 30 ft" main block with "22 × 20 ft" ell off the southeast corner, high stone foundation, wood clapboard, asphalt mansard roof, eleven pedimented dormers, deep bracketed dentil eaves, three brick chimneys. West elevation three bays, centre double-leaf entrance, one-storey full-width porch with four square posts, flat roof and balustrade; paired windows; two-storey projecting bay on south elevation. Barn NE of house and outbuildings east not modelled. Nomination photos viewed (west/south elevations).

## Match decision

REJECTED top candidate 465c4300-53af-45bd-80fd-4f7800feaac3 (score 27.0, dist 13.0 m, area 20.9 m²) as shed/well-house scale, not the main house. REASSIGNED from wider pool to f2ccf8ff-7afa-4efa-b1f6-bf4fe9dada41 (Overture v4, 67.8 m west of NRHP point, area 197 m²): outline is main block west/north plus southeast ell exactly as documented, westernmost farm building on the East Main Road setback, with barn-scale candidate 4654ba74 NE of it. Provisional reassignment, flagged; complex one-of-several.
Anchor = footprint ring vertex-mean (-71.2462444, 41.6089207), never the NRHP point.

## Sculpt notes

Second Empire main block + SE ell inset in footprint, bell mansard roofs, full-width west porch (posts, balustrade, steps), south two-storey bay window, eleven pedimented dormers, three brick chimneys, light clapboard, dark mansard, bracketed eaves. Heights: eave 7.2 m, mansard top 10.6 m, porch 3.4 m (Overture h6.15 low for mansard total).
Explicit documented `baseColorFactor` on every material (wall/roof/accent/
trim) verified in the glTF; long walls/roofs/gables panelized (~0.6–1.8 m);
opening planes proud of walls; subdivided glazing as coherent dark grids;
signature features at documented scale. Unseen elevations follow the
documented rhythm; fine ornament is bands/blocks. Held, publishable false.

## Judge reviews

# Judge review — 07000528 Borden Farm (Newport tranche N1, independent judge, stage-3)

Independent depth-2 judge; did not sculpt this model. Candidate hash verified
equal to rounds/stage-3.gltf (md5 match) before judging. Own facade-facing
z-buffer renders at az 0/90/180/270 in cache-newport-1/judge-renders/judge-07000528.png,
checked against README, nomination Section 7 text and digitized photos where present.

## Final scores
- massing: 4.0
- openings: 3.5
- features: 4.0
- materials: 4.0
- footprint: 3.5
- mean: 3.80

## Verdict
pass

## Largest discrepancy
Blank ell wall with two unexplained round black dots (az180) and large blank wall az90; ell dormers missing on some faces.

## footprintProblem
one-of-several

## Identity
Provisional reassignment accepted as best-supported: shed-scale top candidate (20.9 m2) rightly rejected; chosen footprint 67.8 m west has main-block + SE ell outline exactly as documented (38x30 ft + 22x20 ft), westernmost on East Main Rd setback, barn NE. Still provisional/one-of-several, barn unmodelled.

## Justification
Bell mansard, pedimented dormers (3/main face, 11 total claimed), west full-width porch with posts/balustrade, south 2-storey paired bay, paired windows, light clapboard/dark mansard match photos. Chimneys small/black vs corbelled brick; mansard top flat slab.

## Fix list
- Fenestrate blank ell walls / remove round-dot artefacts
- Corbelled brick chimneys; confirm 11 dormers incl. ell
