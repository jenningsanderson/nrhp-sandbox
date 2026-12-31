---
nrhp_ref: 786700
name: Fernley Community Church
state: nevada
county: Lyon
city: Fernley
address: 80 S. Center St.
gers_id: c704b60e-bf3d-4869-8cfc-ddaaae633076
overture_version: 2
status: finished
held_reason: null
lon: -119.2525933
lat: 39.60655095
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000414
sculpt: sculpt.py
anchor:
  lon: -119.2525933
  lat: 39.60655095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008c41711129d05dc0705177afa4cd4340ba7482ec2bd05dc0e1968fa4a4cd43409c16bce82bd05dc0244ad63ca2cd43406ee3aa0d29d05dc0b304be47a2cd43408c41711129d05dc0705177afa4cd4340
  bbox:
  - -119.2526809
  - 39.6065136
  - -119.2525057
  - 39.6065883
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000414 — Fernley Community Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

Stucco 1-story church facing east, steep gable-front roof (asbestos shingles), lower rear el with gable roof, open entry vestibule with shallow arched opening + gable roof + vent grill, open belfry at front gable peak, 3 double-hung 1/1 windows each side + smaller el window north / secondary door south, stucco-brick chimney north between 2nd/3rd windows, 2 small rear windows. Photo 1 confirms belfry, arched porch, sign.

Heights: Eave 3.6/ridge 6.6/belfry 7.9 m from Photo 1 steep gable proportions; Overture height 4.87 is roof-mean, not ridge.

## Match decision

cand0 score 36.2 (margin 12 over 24.2), 3.8 m, 122 m2, named Living Faith Christian Fellowship (current name in photo); 15.0x8.3 m E-W, front east (+u). South candidate rejected as separate building.
Chosen candidate index 0: score 36.2, dist 3.8 m, area 122.0 m2,
name 'Living Faith Christian Fellowship', evidence ['dist 3.8m']. Anchor = footprint ring vertex-mean
(-119.2525933, 39.60655095), never the NRHP point [-119.25250337899996, 39.60662218400006].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.

## Judge reviews

# Judge — 03000414 Fernley Community Church

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 4/3.5/4/4/4.5
Final scores: 4/3.5/4/4/4.5 = 4.00
Verdict: PASS
Largest discrepancy: Open belfry reads as X-braced solid panel; side-window rhythm/trim simplified vs 3+el per side
footprintProblem: none

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy.
