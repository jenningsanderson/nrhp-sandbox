---
nrhp_ref: 82004115
name: Parker and Weeter Block
state: utah
county: carbon
city: Price
address: 85 W. Main St.
gers_id: 5a8c763b-adc7-4825-8a7a-ebd42efa33b6
overture_version: 2
status: held
lon: -110.812897375
lat: 39.59930645
eave_height_m: 8.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004115
anchor:
  lon: -110.812897375
  lat: 39.59930645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000034f6be404b45bc030606e9cb9cc434020cfd32508b45bc08991cab9b9cc4340def64e1608b45bc04573ae72b2cc4340158c4aea04b45bc051ab9e82b2cc4340034f6be404b45bc030606e9cb9cc4340
  bbox:
  - -110.8129973
  - 39.5991958
  - -110.8127986
  - 39.5994179
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 82004115 — Parker and Weeter Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story brick commercial block, 3 bays wide x 6 deep, flat roof, Prairie/Classical: paired brackets+dentils at cornice, central parapet projection, light-brick banding outlining bays, geometric ornament panels, second-story double-hung windows grouped 4 between pairs on facade, two windows/bay on north side, two storefronts + central recessed stair door. Photos pp.1-4 viewed (NE/SE facades, corner block).

## Match decision

Top candidate point-in score 90, 408 m2 17x24.6 m (facade north, depth south). Confident; current name Farlaino's Cafe in Overture.
Anchor = footprint ring vertex-mean (-110.812897375, 39.59930645), never the NRHP
point [-110.81296457899998, 39.59933190300006]. Footprint 408.0 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap'], name Farlaino's Café.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 8.0 m, total 8.6 m. Parapet 8.0/total 8.6 m two commercial stories from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: north facade 3 bays grouped second-story windows enlarged, two storefronts + recessed stair door enlarged, side two-windows-per-bay enlarged, light-brick banding (trim), bracket/dentil cornice, central parapet projection raised, darker brick, dark glass. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 82004115 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Facade is nearly blank: 3-bay/6-deep rhythm, grouped second-story windows, storefronts and cornice ornament are missing.
footprintProblem: none

Fix instructions: Add north facade 3 bays with grouped windows, two storefronts + recessed stair door, side two-windows-per-bay, light-brick banding, bracket/dentil cornice and central parapet projection; darken brick.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Grouped second-story windows and storefronts now read on the facade, but bracket/dentil cornice, central parapet projection and light-brick banding are weak and brick is beige.
footprintProblem: none
Regression check: Improved vs stage-3 (facade no longer blank); openings regular, no regression.
