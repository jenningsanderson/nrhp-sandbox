---
nrhp_ref: 00000609
name: Jones General Store and Esso Station
state: arkansas
county: pike
city: Langley
address: AR 84 W.
gers_id: cc7bb907-be43-4ecd-9dd5-93f7d5d26344
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.85092043333333
lat: 34.311746533333334
eave_height_m: 3.5
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000609.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000609.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000609
sculpt: sculpt.py
anchor:
  lon: -93.85092043333333
  lat: 34.311746533333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dd0c37e0737657c0ac376a85e927414017a9e628767657c0a618d643ea27414058dd8f80767657c08406ac66e72741408276e2cd757657c06663ca2ce727414070952710767657c01ab84d02e52741400c60257a747657c03e7ac37de4274140dd0c37e0737657c0ac376a85e9274140
  bbox:
  - -93.8509828
  - 34.3116605
  - -93.8508225
  - 34.3118367
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000609 — Jones General Store and Esso Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1939 one-story fieldstone-clad Jones General Store/Esso Station, rectangular plan original rear projection, cast-concrete foundation, hipped asphalt-shingle roof, front (NE) car porch on three large square fieldstone columns concrete capitals, two symmetrically placed doors separated by pair of 2/2 double-hung windows flanked by window pairs, concrete lintels/sills, blank side elevations, rear two-light door, round millstone embedded near east corner of front. Section 7 read, rear/millstone photos viewed; no front photo in Text PDF (Photos PDF placeholder).

## Match decision

Chosen GERS `cc7bb907-be43-4ecd-9dd5-93f7d5d26344` v4, score 90.0, dist 0.0 m,
area 196.2 m², sources Microsoft ML Buildings.
score 90.0 point-in-footprint, dist 0.0m, area 196.2m2, margin 87.4; irregular ML outline along NE-SW axis includes car porch/rear projection. Identity confident, outline simplified to body+porch.
Anchor = footprint ring vertex-mean (-93.85092043333333, 34.311746533333334), never the NRHP point
(-93.85094540699998, 34.31171859400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -38°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 3.5 m / total 5.4 m from nomination form and photo proportion.
Palette wall [0.55, 0.48, 0.4, 1], roof [0.3, 0.28, 0.26, 1], accent [0.75, 0.72, 0.66, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 00000609 Jones General Store and Esso Station (arkansas/pike)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: front (NE) symmetric doors/window pairs and embedded millstone are swallowed by the oversized car-porch/hip roof and do not read
footprintProblem: none

One-storey fieldstone body, hipped roof, rear projection, blank side elevations and car porch on large square columns are in kind, and footprint (point-in) fits. Photo shows a lower, wider-eaved hip; model roof mass dominates and front fenestration/millstone detail is not legible in either render. Stone palette is flat tan rather than variegated fieldstone.

Regression/detail: side blankness correctly retained; front window regularity cannot be verified from model (sparse); millstone/signage detail absent, columns present but oversized.
