---
nrhp_ref: 78000338
name: Whipple House
state: new-hampshire
county: grafton
city: Ashland
address: 4 Pleasant St.
gers_id: a9c010cf-aa4a-4ea1-b8e4-01f986c5f543
overture_version: 1
status: finished
held_reason: null
lon: -71.6322421
lat: 43.6943961
eave_height_m: 3.4
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000338
sculpt: sculpt.py
anchor:
  lon: -71.6322421
  lat: 43.6943961
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007c43e1b375e851c07e912b50e6d8454094f540d076e851c0baa9dc9fe6d845408dedb5a077e851c02e35e785e0d84540277e310079e851c034c40ce8e0d8454075bcb84379e851c00bc160edded8454040f7e5cc76e851c088580e3eded84540c31db97f76e851c0b1b7de80e0d84540d0e8b3a874e851c06a392bfddfd845402446cf2d74e851c0c7ed3c96e3d845409afdcbff75e851c0e5ec4218e4d845407c43e1b375e851c07e912b50e6d84540
  bbox:
  - -71.6324014
  - 43.6942823
  - -71.632091
  - 43.6945381
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000338 — Whipple House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1837 1.5-story brick Cape, American bond, cut-granite foundation, 5x4 bays, central 4-panel door recessed behind 3-centered arch with transom/sidelights, 12/8 sash granite lintels wood sills louvered shutters, 2 gable dormers front slope (1916), interior end chimneys each slope, frame rear ell (2-story), frame sheds N+S. Photo: dark brick 5-bay front, paired-window dormers, 4 chimneys, white ell left/rear.

## Match decision

REJECTED top 0a1fb360 (0.2m to NRHP point, unnamed 170m2) and 29fc645c: NRHP point is displaced north. Chosen a9c010cf named 'Whipple House' 60.5m, complex outline = brick main (E) + rear ell + S shed; Ashland Historical Society museum at 14 Pleasant St coords match this footprint. identity_held flag in report only for point displacement.
Chosen GERS `a9c010cf-aa4a-4ea1-b8e4-01f986c5f543` v1, score 25.0, dist 60.5 m,
area 312.7 m², name Whipple House, sources OpenStreetMap.
Identity: confident reassigned (named footprint; museum coords 43.694341,-71.632043 match centroid; NRHP point ~80m N).
Anchor = footprint ring vertex-mean (-71.6322421, 43.6943961), never the NRHP point
(-71.63206936099994, 43.69507019500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -11°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.4 m / total 7.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 78000338 Whipple House
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: South shed is detached with a gap and ell/shed massing is oversimplified; connect/place per complex outline.
footprintProblem: complex
Brick Cape main block, paired-window dormers, five-bay front and four chimneys match the photo.
Central arched door, shuttered sash and granite lintel rhythm are regular and convincing.
White rear ell is present; frame sheds are crude and one reads as a separate building.
Named footprint/museum coordinates resolve identity despite displaced NRHP point; complex fit only.
