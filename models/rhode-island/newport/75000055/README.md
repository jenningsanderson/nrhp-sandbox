---
nrhp_ref: '75000055'
name: Malbone, Francis, House
state: rhode-island
county: Newport
city: Newport
address: 392 Thames St.
gers_id: 56977885-b84f-4d07-90e5-6068f363edaa
overture_version: 3
status: finished
lon: -71.3142404
lat: 41.4829144
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000055
sculpt: sculpt.py
anchor:
  lon: -71.3142404
  lat: 41.4829144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca37dbdc18d451c08ef85ff8d2bd444084132c6920d451c0e8e73c19d2bd4440eaf2412a20d451c07f8ba94fcdbd44402f17f19d18d451c0259ccc2ecebd4440ca37dbdc18d451c08ef85ff8d2bd4440
  bbox:
  - -71.3144782
  - 41.4828281
  - -71.3140025
  - 41.4830008
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 8b075a58-4dd3-432c-b672-f881934a7d01
  judge_agent: e4972ab2-78fd-4f94-b085-f3a31f26e375
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000055 — Malbone, Francis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256[:16] ad307ba5121842ee), verified standalone
2026-12-31. Facade render `render.png` compared with nomination photos/text.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1758 Francis Malbone house, one of Newport's largest pre-Revolutionary houses, Thames Street front (west); nearly square plan beneath hipped roof with low monitor (Rhode Island feature); sandstone foundation, timber frame within brick exterior, creamy yellow painted brick; five bays front/rear (west/east), four bays sides; three belt-courses (below first windows/sills, above them, second-storey sills), second belt stopped at doorway; main doorway pediment on half-round fluted Ionic columns; eaves cornice wooden mouldings on modillions; windows simply recessed (former console cornices gone).

## Match decision

Chosen top candidate score 37.3 at 2.7 m, area 616 m2: merged Thames Street row footprint (38 m long). Documented nearly-square house inset modelled at west/Thames end only (14x14 m); eastern merged mass excluded, footprint_problem too-big. Next candidates are also merged rows, none is the square house alone.
Chosen GERS 56977885-b84f-4d07-90e5-6068f363edaa (Overture version 3, score 37.3, distance 2.7 m, area 616.3 m2).
Anchor = footprint ring vertex-mean (-71.31424035, 41.48291445), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Eave 7.6 m / monitor top 10.8 m from documented two storeys plus hipped roof and low monitor; Overture height 7.2 m near eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 75000055 Malbone, Francis, House

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-75000055.png`
(az 0/90/180/270 + iso). Candidate sha256
ad307ba5121842eeab352cbb41933391facc1459ecaa901c1ea3c8500c954bde = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 4.0/3.0/3.5/4.0/3.5 = 3.60
Verdict: PASS
Largest discrepancy: One side elevation is completely blank despite documented four-bay sides
footprintProblem: too-big

## Identity assessment

Identity accepted: 2.7 m top candidate is merged 616 m2 Thames row; documented nearly-square house inset at west/Thames end only (14x14 m), eastern merged mass excluded, inset not inflated. footprint_problem too-big correct.

## Per-category justification

- Massing/roof: nearly square two-storey block, hipped roof and low monitor correctly read; monitor/chimney somewhat heavy.
- Openings/bays: five-bay Thames front/rear and four-bay one side regular; opposite side blank (largest discrepancy), windows tall/dark but rhythm sound, no irregular regression.
- Features: three belt courses (two strong, low third present), pedimented doorway on columns and eaves cornice present; Ionic/fluted detail and modillions simplified, door light plaque invented-looking.
- Materials/color: explicit creamy-yellow painted brick [0.90,0.82,0.58], roof [0.34,0.35,0.38], trim [0.96,0.93,0.86] matches text; sandstone foundation band present.
- Footprint fit: Thames-end inset respects merged row, does not fill eastern mass; anchor unverified.

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

None required for pass; largest discrepancy is a future improvement item.
