---
nrhp_ref: 79000213
name: Dexter, David, House
state: new-hampshire
county: sullivan
city: Claremont
address: Dexter Heights
gers_id: 65fdd198-dac3-4609-8815-398d80a8f6e3
overture_version: 4
status: finished
held_reason: null
lon: -72.336715225
lat: 43.376987975
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000213
sculpt: sculpt.py
anchor:
  lon: -72.336715225
  lat: 43.376987975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bfa3213e8b1552c067857d9642b04540055e1c4b8e1552c079944a7842b0454082c41b3e8e1552c009b7c6b13fb0454071aab5308b1552c08c67d0d03fb04540bfa3213e8b1552c067857d9642b04540
  bbox:
  - -72.3368099
  - 43.3769438
  - -72.3366205
  - 43.3770321
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000213 — Dexter, David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: assumptive identity_held (reassigned; size/orientation convergence).

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular 2.5-story Federal house, symmetrical south facade two windows either side of central entry, five second-story windows, east/west ends four windows first/second story plus three attic windows under roof slope, asphalt-tile roof with two south dormers and one rear dormer, granite-faced brick foundation, elaborate central doorway with pilasters/entablature/triglyph frieze/dentils, narrower similar east entrance, original 12/12 sash, narrow clapboards, two chimneys; moved 1975 to hilltop Dexter/Lincoln Heights, rear ell removed. Photos (south+east, south+west) viewed.

## Match decision

REJECTED nearest aa1ab7fa (28.8m,32.5m2,5.4x6.0m) as shed-sized, cannot be the 5-bay 2.5-story house. REASSIGNED to 65fdd198 (38.4m,140.4m2,15.1x9.4m): only house-sized candidate, long axis E-W matching south facade/east-west ends in nomination. identity_held assumptive (25-50m, convergence on size/orientation).
Chosen GERS `65fdd198-dac3-4609-8815-398d80a8f6e3` v4, score 1.6, dist 38.4 m, area 140.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.336715225, 43.376987975), never the NRHP point (-72.33728565499996, 43.37699687800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 2°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 6.8 m / total 9.8 m. Eave 6.8m/ridge 9.8m from 2.5-story 5-bay form and photo proportions; chimneys to 10.7m.
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.

## Judge reviews

# Judge review — 79000213 Dexter, David, House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Add the narrower east entrance with similar doorway treatment; identity rests on size/orientation convergence at 38 m.
footprintProblem: unsure-match

Symmetrical 5-bay south facade, central elaborate doorway with entablature/pilasters, two south dormers plus rear dormer and two chimneys match Section 7.
End elevations have four windows over two floors plus attic windows under the slope, as documented.
East entrance missing; triglyph/dentil doorway detail simplified to boxes.
Reassigned footprint is the only house-sized candidate with E-W axis; plausible but unconfirmed.
