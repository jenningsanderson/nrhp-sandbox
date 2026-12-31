---
nrhp_ref: '100002448'
name: Shumaker Naval Ammunition Depot (NAD) 500-Man Barracks
state: arkansas
county: calhoun
city: East Camden
address: S side of AR 274 between Spellman Rd. & AR 203
gers_id: 5e7fe8ea-77f6-4f5f-9785-1687f38924a9
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.71580998888889
lat: 33.627718288888886
eave_height_m: 6.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002448
sculpt: sculpt.py
anchor:
  lon: -92.71580998888889
  lat: 33.627718288888886
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000c4e9245bdd2d57c088c2c2a453d040401ed9017cdc2d57c07eca8c124fd040409b70afccdb2d57c0721cd36e4fd04040ce5fd7e5ca2d57c06e6e4c4f58d04040c2df2f66cb2d57c0c6dbeff55ad04040d7964bf4c32d57c05ea8b2de5ed040407e795cafc42d57c0aa7b09ba62d040401a225d22cd2d57c00bf20e4b5ed04040fc5069c4cc2d57c0b36ac6585cd04040c4e9245bdd2d57c088c2c2a453d04040
  bbox:
  - -92.7166355
  - 33.6274131
  - -92.7150851
  - 33.6280129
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
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002448 — Shumaker Naval Ammunition Depot (NAD) 500-Man Barracks

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1952 Z-shape two-story 500-Man Barracks (18-A/18-B, two contributing buildings), blonde brick, cast-concrete foundation, red shingle roof wide overhanging eaves, paired/single 6-over-3 awning windows aligned both floors, cast-concrete cantilevered sun shades over first-floor windows, standing-seam metal door awnings (red in photos), large red-framed glass-wall entry protrusions, concrete entry porch/steps. Section 7 read, colour photos/maps in Text PDF viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `5e7fe8ea-77f6-4f5f-9785-1687f38924a9` v4, score 23.4, dist 16.6 m,
area 2330.0 m², sources OpenStreetMap, Microsoft ML Buildings.
score 23.4, dist 16.6m, area 2330.0m2, margin 23.4; nearest <=25m, huge Z outline (u -78..70 at 17deg, offset bars) converges uniquely with Z-plan barracks; assumptive identity_held: this footprint is one of the two contributing barracks (18-A/18-B), second building not in this footprint.
Anchor = footprint ring vertex-mean (-92.71580998888889, 33.627718288888886), never the NRHP point
(-92.71624672499996, 33.62781226300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 17°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 6.2 m / total 7.9 m from nomination form and photo proportion.
Palette wall [0.82, 0.76, 0.62, 1], roof [0.55, 0.22, 0.16, 1], accent [0.62, 0.16, 0.12, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 100002448 Shumaker NAD 500-Man Barracks (arkansas/calhoun)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: only one of the two contributing Z-plan barracks (18-A/18-B) is modelled, and the red glass-wall entry protrusion/sun shades read as small accents at this length
footprintProblem: complex

Very long two-storey blonde-brick bar with offset/Z jog, low red roof, regular paired/single windows on both floors and red door awnings match photos well. Massing is however flattened: wide overhanging eaves and cast-concrete sun shades are barely legible, and the entry protrusion is undersized relative to the photo. Footprint is one barracks only; second contributing building absent.

Regression/detail: window rhythm is regular and aligned both floors (good); silhouette is plain barracks bar with no spurious dormers/chimneys; red entry is present but not the documented large glass wall.
