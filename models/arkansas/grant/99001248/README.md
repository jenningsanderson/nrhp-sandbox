---
nrhp_ref: '99001248'
name: Koon House
state: arkansas
county: grant
city: Sheridan
address: 2959 AR 167
gers_id: 59181e16-9e9b-4359-b107-662258a7197e
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.3997525
lat: 34.26779938
eave_height_m: 2.9
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001248
sculpt: sculpt.py
anchor:
  lon: -92.3997525
  lat: 34.26779938
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ba4e232d951957c0601e32e543224140d190f128951957c042d13c804522414049f59d5f941957c042d13c804522414061376c5b941957c05d1abff04a224140c5e23785951957c02d9622f94a224140aea06989951957c0643f8ba548224140bfd7101c971957c0643f8ba548224140a7954220971957c0601e32e543224140ba4e232d951957c0601e32e543224140
  bbox:
  - -92.399849
  - 34.267697
  - -92.39968
  - 34.267913
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001248 — Koon House #2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; photos viewed in Text PDF; Photos PDF placeholder/not digitized separately)

Koon House #2: single-story intersecting-gable vertical-log residence, irregular plan with carport on northern elevation and gable projection from southern elevation, gable-roof porch anchoring eastern/front elevation sheltering pair of three-over-one windows and two single-leaf entrances, group of three three-over-one windows in north-extending gable wall, small brick chimney at intersection of southern gable with main east-west gable, asphalt shingle roof, concrete-block piers. Photo viewed from south (Text PDF p.12): long log house, carport and shed explaining oversize merged footprint.

## Match decision

Chosen GERS `59181e16-9e9b-4359-b107-662258a7197e` v4, score 29.5, dist 10.5 m,
area 274.2 m², sources Microsoft ML Buildings. ASSUMPTIVE identity_held + merged/complex: score 29.5 (<34), nearest dist 10.5m (<=25m) on AR 167 matching 2959 AR 167, area 274.2m2 far oversize for the log house - footprint evidently merges house+carport+shed (photo); margin 29.5. Sculpted as house massing within merged outline, footprint fit expected low.
Anchor = footprint ring vertex-mean (-92.39975250, 34.26779938), never the NRHP point
(-92.39956570099997, 34.267918062000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0.0°), roof form per nomination.
2. Openings/features: bay rhythm, doors/windows/porch per Section 7/photos.
3. Refinement: columns/piers, chimneys, bands, steps as documented.

Heights eave 2.9 m / total 4.7 m from nomination/photo proportion.
Palette wall [0.62, 0.52, 0.4, 1], roof [0.3, 0.28, 0.27, 1], accent [0.48, 0.3, 0.24, 1], texture vertical log.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 99001248 Koon House #2 (arkansas/grant)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: oversize merged footprint (274 m2, house+carport+shed) with sparse openings; gable porch with paired 3/1 windows and two entrances does not read
footprintProblem: merged

Intersecting-gable vertical-log mass, northern carport, southern gable projection, eastern porch and small chimney are present in kind versus photo. But model sprawls across the merged outline, window groups (east pair, north triple) are missing/irregular, and identity is assumptive nearest on AR 167. Footprint fit is the binding failure.

Regression/detail: window regularity fails (sparse); carport/chimney silhouette present; added roof complexity across merged outline is not evidence-based.
