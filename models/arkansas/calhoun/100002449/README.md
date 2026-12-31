---
nrhp_ref: '100002449'
name: Shumaker Naval Ammunition Depot (NAD) Administration Building
state: arkansas
county: calhoun
city: East Camden
address: 6415 Spellman Rd.
gers_id: acbedc21-fad7-4a24-a3f9-4b6a6059ba0f
overture_version: 6
status: finished
held_reason: null
lon: -92.72163083333334
lat: 33.62849863333333
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002449
sculpt: sculpt.py
anchor:
  lon: -92.72163083333334
  lat: 33.62849863333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000087037c12332e57c0e54350357ad04040031c8c22352e57c0508479347ad04040d3c5014f352e57c098d1d9136ed04040d9e1f956352e57c0cfa854e46bd04040e8be9cd92e2e57c0103cbebd6bd0404015281884282e57c01cea77616bd04040398bcd7d282e57c0f292a4106dd0404074023f4f282e57c0aafd8cc179d04040081566eb2a2e57c045f064dc79d04040fc2191112b2e57c06214048f6fd04040aa0a0dc4322e57c0086ddedd6fd04040815d4d9e322e57c0df104f1b7ad0404087037c12332e57c0e54350357ad04040
  bbox:
  - -92.7220056
  - 33.628277
  - -92.7212103
  - 33.6287295
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002449 — Shumaker Naval Ammunition Depot (NAD) Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1944-45 U-shape two-story blonde-brick Administration Building (Manning Hall), cast-concrete foundation, red shingle hipped roofs, small hipped dormers all elevations, south front central gabled bay with double doors/transom, flat porch roof, round eagle medallion, three second-floor 2/2 windows, flanking bays 12 evenly spaced 2/2 windows per floor, west protruding bay, inner U legs 14 windows/floor. Section 7 read, colour photos/maps in Text PDF viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `acbedc21-fad7-4a24-a3f9-4b6a6059ba0f` v6, score 90.0, dist 0.0 m,
area 1992.1 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, dist 0.0m, area 1992.1m2, margin 90; U outline (south base + north wings, courtyard) and Overture name Manning Hall converge. Identity confident.
Anchor = footprint ring vertex-mean (-92.72163083333334, 33.62849863333333), never the NRHP point
(-92.72161192199997, 33.62833064600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 6.4 m / total 8.6 m from nomination form and photo proportion.
Palette wall [0.84, 0.76, 0.58, 1], roof [0.55, 0.22, 0.16, 1], accent [0.25, 0.28, 0.3, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 100002449 Shumaker NAD Administration Building (arkansas/calhoun)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: central south gabled bay/eagle medallion and flat porch are understated relative to the dense window field
footprintProblem: none

U-plan two-storey blonde-brick mass with red hipped roofs, courtyard, dormers and regular 2/2 window rhythm on outer and inner elevations matches nomination/photos and the point-in-footprint Manning Hall outline. Features are present but small; medallion/porch do not anchor the south front as in the photo.

Regression/detail: openings regular, no irregular window shapes; dormers present on roof slopes, no invented chimneys/spires; signage/medallion token only.
