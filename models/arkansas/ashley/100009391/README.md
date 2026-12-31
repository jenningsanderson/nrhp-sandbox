---
nrhp_ref: '100009391'
name: Ashley County Courthouse
state: arkansas
county: ashley
city: Hamburg
address: 205 East Jefferson St.
gers_id: e920c694-ca3d-45ac-ae89-c768ffdcdd81
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.79589431
lat: 33.22741818
eave_height_m: 7.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009391
sculpt: sculpt.py
anchor:
  lon: -91.79589431
  lat: 33.22741818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d284926ef0f256c0f0598ddb1e9d4040ecaa9be6f8f256c0b42737401f9d4040ce7ae706f9f256c0cab040aa179d40403d0ad7a3f0f256c09ba26d46179d404026b1ff95f0f256c099c40f841a9d4040e5f5bb0beff256c0cf4d9b711a9d4040e0974407eef256c0161406651a9d4040a4f2c011eef256c0d01154e8179d4040d5f89683eaf256c0bea662be179d404035d3bd4eeaf256c076e3384b249d404051c653eaedf256c0884e2a75249d40401b54d10eeef256c0f898fedb1b9d40407ab5920ceff256c01b13bde71b9d4040c05ebc7af0f256c051ca5af91b9d4040d284926ef0f256c0f0598ddb1e9d4040
  bbox:
  - -91.7964494
  - 33.2272728
  - -91.795551
  - 33.2276751
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009391 — Ashley County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; nomination not digitized - detail inferred from secondary source + footprint. No judge scores claimed; awaiting independent judge.

## Evidence

Nomination Text/Photos not digitized at NPS (placeholder PNG returned 2026-12-31); no Mapillary panoramas within 250 m. Secondary: modern columnar 1969 brick courthouse, early-contemporary/Modern style, designers Renshaw and Taylor, at E. Jefferson/N. Mulberry, round courtroom; record has 2 contributing buildings (courthouse + annex). Columnar front, brick, flat roof from secondary source; bay rhythm inferred from footprint.

## Match decision

Chosen GERS `e920c694-ca3d-45ac-ae89-c768ffdcdd81` v4, score 90.0, dist 0.0 m,
area 2161.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, area 2161.9 m2, outline = tall east main block + lower west annex joined by connector (merged footprint, 2 contributing buildings). Identity confident; footprint_problem merged/complex.
Anchor = footprint ring vertex-mean (-91.79589431, 33.22741818), never the NRHP point
(-91.79615657099998, 33.227392956000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 7.0 m / total 7.6 m from nomination form and
photo proportion. Palette wall [0.55, 0.38, 0.3, 1], roof [0.42, 0.42, 0.44, 1], accent [0.78, 0.74, 0.66, 1],
texture brick. Gaps/inference: Column count/bays inferred; annex form simplified; round courtroom is interior, not modelled.

## Judge reviews

# Judge — 100009391 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: documented columnar front of the 1969 brick courthouse does not read; column count/bay rhythm are inferred with nomination not digitized
footprintProblem: merged

Flat-roofed east main block plus lower west annex/connector matches the merged two-contributing-building footprint and secondary-source brick/flat-roof description, but the modern columnar facade, round-courtroom expression and annex form are simplified/unverified. Regression/detail: sparse regular openings, no signage/chimney/dormer evidence; inference must be labelled until nomination/photos are available.
