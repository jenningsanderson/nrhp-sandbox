---
nrhp_ref: 84002074
name: Brown's Hall-Thompson's Opera House
state: nevada
county: Lincoln
city: Pioche
address: N. Main St.
gers_id: 3ce79180-e84f-4e88-988d-c2847c37ec01
overture_version: 2
status: finished
held_reason: null
lon: -114.45098437499999
lat: 37.930108525
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002074
sculpt: sculpt.py
anchor:
  lon: -114.45098437499999
  lat: 37.930108525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a39083ada9c5cc03b63a93f0cf742408efe3cb2de9c5cc0f114cd5e11f74240ab8779a0df9c5cc03a5739590ff7424007e28629db9c5cc0c56691370af742408a39083ada9c5cc03b63a93f0cf74240
  bbox:
  - -114.4511491
  - 37.9299993
  - -114.4508195
  - 37.9302176
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002074 — Brown's Hall-Thompson's Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1873 Brown Hall/Thompson Opera House, 2-story wood-frame Victorian/Greek Revival temple form, gable end front (west), clapboard facade, wide entablature/boxed cornice/frieze, 4 openings each story front (3 tall double doors + stair door below, 4 shorter double doors above), former porch/balcony removed, board-and-batten sides with 3 double-hung windows each, small shed rear addition. Photo 1: pedimented gable, 4 bays, Gem Theater against south wall.

Heights: Eave 7.6/ridge 10.4 m: 2-story temple-form hall, Photo 1 proportions.

## Match decision

cand0 score 44.4, name Thompson Opera House, 14.9 m, 251.6 m2, 29.6x8.6 m; u=144deg toward front NW (+u gable end), Gem side is -v (south). Gem cand rejected here (separate 1937 building).
Chosen candidate index 0: score 44.4, dist 14.9 m, area 251.6 m2,
name "Thompson's Opera House", evidence ['dist 14.9m', "name-sim 0.77 'Thompson's Opera House'"]. Anchor = footprint ring vertex-mean
(-114.45098437499999, 37.930108525), never the NRHP point [-114.45127289599998, 37.93006486000007].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.

## Judge reviews

# Judge — 84002074 Brown's Hall-Thompson's Opera House

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 4/3.5/3.5/3.5/4
Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Fourth front bay at edge and opera-house lettering not legible; side board-and-batten rhythm simplified
footprintProblem: none

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy.
