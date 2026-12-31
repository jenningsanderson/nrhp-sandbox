---
nrhp_ref: 543
name: Peck--Porter House
state: new-hampshire
county: cheshire
city: Walpole
address: Main St., jct. with Middle St.
gers_id: e2bdf0ac-a650-4ce9-93d7-ac5ba245609b
overture_version: 4
status: finished
lon: -72.42669791666667
lat: 43.078155900000006
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001037
sculpt: sculpt.py
anchor:
  lon: -72.42669791666667
  lat: 43.078155900000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000111c9771531b52c06bca5f6b008a454019a9f7544e1b52c0ad495c6cff894540554e7b4a4e1b52c02a519bddff8945400902bfa14b1b52c04e131159ff894540cee90d524b1b52c05ea0a4c0028a4540db08d517531b52c0f85e3244048a4540111c9771531b52c06bca5f6b008a4540
  bbox:
  - -72.426968
  - 43.0781051
  - -72.4264722
  - 43.0782552
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001037 — Peck--Porter House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text Section 7 read + Photos PDF p.1 viewed: 1839 Greek Revival 2-story clapboard, east 3-bay facade, pedimented prostyle portico on four 2-story fluted Doric columns, flushboard pediment with semi-elliptical louvered fan, single-story columned side porches N+S, slate roof, tall brick chimneys at three corners, sidehall entry north end with sidelights+transom, triple-hung 6/6/6 first-floor and 6/6 second-floor sash with blinds, 1.5-story rear wing linking to attached barn at right angles (cupola in photo).

## Match decision

Top candidate e2bdf0ac score90.0 dist0 point-in-footprint area484m2; Red Brick House candidate 214m rejected by name/distance. Footprint spans main+wing+barn E-W. Identity: confident (point-in-footprint). Chosen GERS `e2bdf0ac-a650-4ce9-93d7-ac5ba245609b` v4,
score 90.0, dist 0.0 m, area 484.4 m², sources
Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.4266979, 43.0781559), never the NRHP point
(-72.42660746999996, 43.07812578800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at 0° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 7.2 m / total 10.4 m. Eave 7.2m/total 10.4m pediment from 2-story portico form + photo proportion; no Overture height used.

## Judge reviews

# Judge review — 00001037 Peck--Porter House
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Portico pediment is a flat slab/thin prism with no triangular flushboard pediment silhouette — rebuild pediment and semi-elliptical fan.
footprintProblem: none
Two-story Greek Revival main block, 1.5-story rear wing and right-angle barn with cupola match the photo and point-in-footprint match (484m2).
East 3-bay sidehall facade, tall first-floor sash and four 2-story portico columns plus single-story side porches are present and regular.
Chimneys at three corners are modelled but dark gray rather than tall brick; slate/clapboard otherwise correct.
Detail pass: cupola present and not oversized; missing pediment triangle is the largest identity-feature loss.
