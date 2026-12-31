---
nrhp_ref: 16000643
name: Noyes, George Washington, House
state: new-hampshire
county: coos
city: Gorham
address: 2 Prospect Terrace
gers_id: 0aa474ba-0ed6-4816-be0f-a854dfa15e4a
overture_version: 4
status: held
lon: -71.1713779
lat: 44.3889386
eave_height_m: 8.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000643.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000643.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000643
sculpt: sculpt.py
anchor:
  lon: -71.1713779
  lat: 44.3889386
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000766968a8f6ca51c03f4c67ccc931464023cd6960f5ca51c0a5cf5845c93146404145d5aff4ca51c09d1a1eb1cc31464058c6866ef6ca51c085beaa69cd314640f31483d1f6ca51c0fdb2c57fcb3146409f58a7caf7ca51c0ebff1ce6cb3146405d0a5927f8ca51c051e56a1aca314640f88667aef8ca51c0b049c851ca314640094e7d20f9ca51c0ff62111ec8314640e5d022dbf9ca51c0e77c676ac83146402d4fd65efaca51c09542c5ddc53146401b88c0ecf9ca51c0065acbaec5314640c7ce801ffaca51c007184cb2c43146401070ad9bf7ca51c0badc60a8c3314640a54929e8f6ca51c029a03f23c7314640bde71b2cf7ca51c0ed11c53fc7314640766968a8f6ca51c03f4c67ccc9314640
  bbox:
  - -71.1715314
  - 44.3887835
  - -71.1711845
  - 44.3890812
publishable: false
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (coos-0): assumptive merged house+ell+barn identity
  unverified, footprint fit 2; turret octagon/pointed cap vs documented three-sided
  turret with flat cap (JUDGE)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (coos-0): assumptive merged house+ell+barn
    identity unverified, footprint fit 2; turret octagon/pointed cap vs documented
    three-sided turret with flat cap (JUDGE)'
  sculptor_agent: 96a67e14-539c-4893-a3c9-17b0fa3efe3a
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000643 — Noyes, George Washington, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

Three-story Queen Anne, side-gable main block 3 bays, central ell 2x2 bays, single-story connector to large 1-1/2 story barn; wood clapboard/shingle, brick foundation on granite, asphalt roof, gable dormer over SE bay, shed dormer center, octagonal turret SW with steep shingled cap, patterned brick chimney, wrap-around screened porch on brick piers with turned columns/spindle frieze, blue/teal paint with cream trim in 2016 photo (south+east facades viewed, barn right).

## Match decision

assumptive identity_held: nearest 0aa474ba dist10.3m score29.7 margin over 9.6, 398.6m2 merged house+ell+barn ML outline consistent with connected complex in text; no name/address tag in candidate, so flagged. Chosen GERS `0aa474ba-0ed6-4816-be0f-a854dfa15e4a` v4, score 29.7,
dist 10.3 m, area 398.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.1713779, 44.3889386), never the NRHP point
(-71.17130103099998, 44.388701997000055).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/domes/turrets, porch/steps as documented.

5. Fix round stage-5 (judge 3.00, merged outline modelled oversize): main block shrunk from 15x19 m to 10.5x11 m at photo proportions inside the merged house+ell+barn outline, ell 6x8 m, single-story connector and 6.7x11 m barn distinguished. Turret cap rebuilt as a flared two-tier shingled cap over a shingle band, with sash at three levels. Wrap porch rebuilt with deck, sloped roofs, brick piers, turned columns, spindle frieze under the roof edge and railing (was a flat slab on posts). Patterned chimney bands and shingle-textured gable added. Regression check: regular three-bay south rhythm retained; identity remains assumptive and flagged.


6. Fix round stage-6 (re-judge 3.40, turret cap 14.6 m vs stated total 12.4 m): turret shaft/band lowered (10.6→9.6 m) and flared two-tier shingled cap compressed so its apex lands exactly at 12.4 m, level with the main ridge; turret sash respaced to three levels below the band. Chimney top likewise corrected 13.6→12.4 m and SE dormer lowered (top 12.31 m), so model max height is exactly the stated 12.4 m (verified in candidate.gltf accessors). Detail: barn south gable loft window + door and ell south sash (two floors) added where gable/ell ends were near-blank. Regression check: three-bay rhythm retained; identity remains assumptive/merged and flagged.
Heights eave 8.6 m / total 12.4 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 16000643 Noyes, George Washington, House
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged house+ell+barn outline is modelled at oversize with a 15x19m main block; verify identity/scale and shrink house to photo proportions.
footprintProblem: merged

Assumptive nearest candidate (10.3m, no name/address tag) — identity rests on merged-outline consistency alone.
Photo shows a tall Queen Anne with SW octagonal turret, wrap porch, dormers and blue/teal paint; all are present in kind.
But main-block footprint/depth and barn are inflated, turret cap is a plain cone not the flared shingled cap, and porch is a flat slab on posts.
Window rhythm is regular but generic; patterned chimney, spindle frieze and shingle gable texture are missing.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Assumptive merged house+ell+barn identity unverified; also turret cap reaches 14.6m vs stated total height 12.4m — verify identity and cap height.
footprintProblem: merged
Main block shrunk to photo scale inside the outline, ell/connector/barn distinguished, flared two-tier turret cap, porch on brick piers with spindle frieze and patterned chimney all read; three-bay rhythm regular.
Openings remain generic and barn/ell gable ends are near-blank; complexity added is documented, not a regression.
Improvement vs prior mean 3.00 (+0.40), but footprint fit 2 keeps it HELD.

## Re-judge after stage 6
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Assumptive merged house+ell+barn identity remains unverified (footprint fit 2); also turret is a full octagon with pointed two-tier cap vs text's three-sided turret with flat cap section and metal cresting.
footprintProblem: merged
Height defect fixed exactly: model bounds max 12.4m = stated total (turret apex, chimney and SE dormer all corrected), and barn south loft/door plus ell south sash fill the near-blank ends; candidate.gltf verified identical to rounds/stage-6.gltf.
No bay-rhythm regression vs stage 3 and complexity added is documented, though the compressed cap makes the turret read weaker in render than stage 3's oversized cone; SE three-sided bay still missing.
Improvement vs stage-5 mean 3.40 (+0.20); mean clears 3.5 but footprint fit 2 keeps it HELD.
