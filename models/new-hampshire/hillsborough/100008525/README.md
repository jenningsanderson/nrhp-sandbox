---
nrhp_ref: 100008525
name: Goodell Company Mill
state: new-hampshire
county: hillsborough
city: Antrim
address: 42 Main St.
gers_id: 7c40bbe9-b8ab-4284-81b3-ef74010d1aec
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.9378805
lat: 43.02743415
eave_height_m: 8.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008525
sculpt: sculpt.py
anchor:
  lon: -71.9378805
  lat: 43.02743415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000267ed64606fc51c055a0168387834540f0a9f7af07fc51c0bb2308fc868345400909073106fc51c0d16a92697e8345403fdde5c704fc51c06ce7a0f07e834540267ed64606fc51c055a0168387834540
  bbox:
  - -71.9379692
  - 43.0272953
  - -71.9377918
  - 43.027573
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008525 — Goodell Company Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Not digitized at NPS pdfhost/GetAsset (placeholder PNG). Web: five adjoining brick mill buildings 1867-c.1895 plus sixth c.1900, 42 Main St; Mapillary pano (creator Lanka6359, CC BY-SA) viewed: Main-St brick block 2 main floors + basement, segmental-arched windows white trim, flat/low roof, long facade along Main.

## Match decision

confident point-in-footprint: score90 dist0 area213.5 (29.9x7.1m Main-St block); REJECTED df147746 merged 1180m2 complex behind/west as primary (complex context only). Anchor = footprint ring vertex-mean (-71.9378805, 43.02743415), never the NRHP point [-71.93787237999999, 43.02741050000003].
Primary GERS `7c40bbe9-b8ab-4284-81b3-ef74010d1aec` v1, score 90.0, dist 0.0 m, area 213.5 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 104°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 8.2 m / total 8.8 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
5. Stage-5 fix (judge HELD 3.40, complex): adjoining mill buildings of the five/six-building complex massed behind the Main-St block as three stepped brick ranges with arched windows (complex-context massing, not footprint-locked); main eave lowered 9.5m to 8.2m so the block is no longer slab-like. Regression/detail check: render viewed, nine-bay segmental-arch rhythm kept regular. Awaiting re-judge.

## Judge reviews

# Judge review — 100008525 Goodell Company Mill
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Only the 29.9x7.1m Main-St block is modelled; add or explicitly mass the other adjoining mill buildings of the five/six-building complex behind it.
footprintProblem: complex
Point-in-footprint identity for this block is confident and its long brick facade, segmental-arch bays and flat/low roof read correctly.
Nine regular bays on both long sides and a centred door/chimney are inference beyond the Mapillary view; rear elevation rhythm is unverified.
Eave 9.5m is tall for two main floors plus basement and makes the narrow block slab-like in render.
Brick with pale trim matches evidence; white window trim is only weakly expressed.
As a model of the listed mill complex it is incomplete, hence held despite a sound single-block footprint.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Footprint-lock the adjoining complex ranges to the rejected merged outline (df147746) and verify their heights/roof forms; the three stepped ranges are asserted, not evidence-locked.
footprintProblem: complex
No net change vs prior 3.40: adjoining five/six-building complex is now massed behind the Main-St block and the main eave lowered 9.5 m to 8.2 m, removing the slab-like proportion.
Regression check vs stage 3: nine-bay segmental-arch rhythm kept regular, but the new gabled/flat ranges overlap messily in render — complexity added without footprint evidence is a defect offsetting the completeness gain.
Held below 3.5 as a model of the listed complex, though the Main-St block itself is sound.
