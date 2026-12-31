---
nrhp_ref: '85002097'
name: Lane School II
state: idaho
county: kootenai
city: Lane
address: Lanz Rd.
gers_id: 45c94629-e6ce-4a1a-8dc1-5c6dd207b944
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.53594192
lat: 47.50687964
eave_height_m: 4.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002097
sculpt: sculpt.py
anchor:
  lon: -116.53594192
  lat: 47.50687964
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003e5a9c314c225dc0f1b4a107e3c04740c606c1994e225dc0e0d91ebde1c04740baff7ee74d225dc0356e2013dfc04740c2f638784b225dc052538149e0c047403e5a9c314c225dc0f1b4a107e3c04740
  bbox:
  - -116.5360474
  - 47.5068077
  - -116.5358563
  - 47.5069284
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002097 — Lane School II

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

30x54ft wood-frame school on raised mortared stone basement, 12x30ft gable-roofed front (north) entry wing, hipped main roof metal over shingles, painted clapboard, shingled entry gable, recessed double-leaf entry with sidelights under nested arch, bold Palladian window centered in entry gable, four large window openings over half of east and west first-floor facades. Photo from northeast.

## Match decision

top candidate score37.3 dist2.7m area115.1m2; rotated diamond outline does not verify T-plan split, massing fills its extent. Chosen 45c94629-e6ce-4a1a-8dc1-5c6dd207b944 v2 score 37.3, dist 2.7 m,
area 115.1 m2. Anchor = footprint ring vertex-mean (-116.53594192, 47.50687964),
never the NRHP point (-116.53583643799999, 47.50687905800004).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -38 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 4.2 m / total 8.0 m from nomination form, documented dimensions
and photo proportion. Wall [0.93, 0.93, 0.91, 1], roof [0.62, 0.64, 0.65, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Clear T-plan inset inside diamond outline on low plinth: hipped main bar, 12ft-wide gabled entry stem projecting north with Palladian arch, sidelit arched entry, stone-basement band, four large windows each east/west facade. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: wrong-shape. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/3/3/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Diamond outline does not verify T-plan; entry wing/Palladian arch and hip massing distorted
footprintProblem: wrong-shape
Final scores: 3/3.5/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: T-plan, Palladian arch and four-window sides now read, but entry stem is narrow/squat against the photo's broad shingled entry gable and diamond outline does not verify the split
footprintProblem: wrong-shape
