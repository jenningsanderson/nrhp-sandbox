---
nrhp_ref: 1835595
name: Mesa Schoolhouse
state: colorado
county: routt
city: Steamboat Springs
address: 33985 S. US 40.
gers_id: fc4528aa-b71e-4a08-950c-570ee88f501a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.80688025714286
lat: 40.41257724285714
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001113
sculpt: sculpt.py
anchor:
  lon: -106.80688025714286
  lat: 40.41257724285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000008F5951DEA2B35AC0427BF5F1D034444076AFEEB3A5B35AC0A7B62FFBD03444407C9DD497A5B35AC0904C874ECF344440C9682E81A5B35AC0B4CC7DCDCD344440954737C2A2B35AC038F35080CD3444408FE62384A2B35AC013735A01CF344440A123038AA2B35AC0B3507CC6CF3444408F5951DEA2B35AC0427BF5F1D0344440
  bbox:
  - -106.8069887
  - 40.4125214
  - -106.8067942
  - 40.4126276
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001113 — Mesa Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1916 one-story 32x42ft gable-roof wood-frame school, lap siding red-painted, wood shingles gable ends, white trim, concrete foundation, exposed rafter tails, metal roof, cupola with flagpole, covered entry porch SE corner, faces east.

## Match decision

score49.1 dist15.9m name-sim1.00 Mesa Schoolhouse margin49.1; 172m2/16.5x11.6m vs documented 125m2 — porch/oversize flagged.
Chosen GERS `fc4528aa-b71e-4a08-950c-570ee88f501a` v2, score 49.1, dist 15.9 m,
area 172 m², margin 49.1, sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.8698511123657227, name 'Mesa Schoolhouse', evidence ['dist 15.9m', "name-sim 1.00 'Mesa Schoolhouse'"].
Anchor = footprint ring vertex-mean (-106.80688025714286, 40.41257724285714), never the NRHP point [-106.80676382399997, 40.412382484000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.5×11.6 m block (u at -0.5°, front +v), gable_v roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.6 m / total 6.4 m — Overture 3.87m ~eave; total with cupola base roof peak 6.4, cupola above.
Gaps/inference: entry porch corner simplified to front porch; flagpole thin cylinder. Mapillary not used.

## Judge reviews

# Independent judge — 07001113 Mesa Schoolhouse (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2.5/3.5/3 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: cupola is a sunken token (flagpole present, no open belfry silhouette) and roof reads hip-like rather than steep front gable; SE entry porch displaced/simplified
footprintProblem: oversize — 172m2 vs documented 125m2
