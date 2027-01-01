---
nrhp_ref: '85001767'
name: Ortonville Free Library
state: minnesota
county: big_stone
city: Ortonville
address: 412 2nd St., NW
gers_id: abeb128e-f4fe-4bd6-872d-9f5777c8835c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.44816584
lat: 45.30849416
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001767
sculpt: sculpt.py
anchor:
  lon: -96.44816584
  lat: 45.30849416
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bdd75aa9b11c58c04fd42d967da74640fa298e03af1c58c0b697d98c78a7464042b11534ad1c58c003e7316f7aa746408f90dcf5ad1c58c0d22e4be07ba746400de36e10ad1c58c085775ecf7ca74640e8ef4a37ae1c58c0781f91007fa7464012836511af1c58c07e10131e7ea74640e2e423ceaf1c58c0bf9d44847fa74640bdd75aa9b11c58c04fd42d967da74640
  bbox:
  - -96.4483436
  - 45.3083664
  - -96.448063
  - 45.308579
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001767 — Ortonville Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1915 Mission Revival library, one story seven bays, red pressed brick + gray stucco upper walls, red ceramic tile hipped roof, enclosed brick entrance porch with gabled tile roof/triangular parapet/granite Free Library panel, six large round-arched windows flanking porch over stucco-brick panels and 8/8 basement windows, four-bay sides with round-arched windows. Photos viewed.

## Match decision

Chosen GERS `abeb128e-f4fe-4bd6-872d-9f5777c8835c` v4, score 56.7, dist 1.2 m,
area 280.3 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 1.2m', "name-sim 0.72 'Ortonville City Public Library'"].
awaiting judge; footprint wider than 22ft nomination depth (porch/ML inflation). Anchor = footprint ring vertex-mean (-96.44816584, 45.30849416), never the NRHP point [-96.44807262399996, 45.308524420000026].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -10..10, v -5.5..5.5 m at -53.3°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.62, 0.28, 0.18, 1], accent [0.72, 0.7, 0.66, 1], texture brick.
Heights eave 4.2 m / total 6.8 m. Eave 4.2m/total 6.8m from one-story form + photo; Overture height 6.4m corroborates.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85001767 Ortonville Free Library

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.0/3.5/3.0/3.0/2.5 = 3.0
Verdict: HELD
Largest discrepancy: modelled 20.0x11.0 m block is much deeper than the documented 22 ft (6.7 m) depth, so the red tile hip roof reads as a large steep pyramid over an inflated plan
footprintProblem: too-big

Massing/roof: one-story seven-bay Mission Revival form, enclosed entrance porch with gabled tile roof and triangular parapet are present, but plan/roof proportions are inflated. Openings/bays: six round-arched front windows with basement windows below and four-bay sides follow the nomination rhythm. Features: porch panel (unlettered), steps and bands present; granite Free Library lettering not modelled. Materials/color: red pressed brick and red ceramic tile correct, but gray stucco upper walls are not differentiated from brick. Footprint fit: named/near footprint (score 56.7/dist 1.2 m) yet 280.3 m2 includes porch/ML inflation beyond the documented depth.

Regression/detail check: stage-3 bands/parapet/steps add no irregular openings; silhouette is correctly hipped with no dormers/chimney, porch gable is not mistaken for a spire.
