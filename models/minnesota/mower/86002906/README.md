---
nrhp_ref: '86002906'
name: Paramount Theater
state: minnesota
county: mower
city: Austin
address: 125 Fourth Ave. NE
gers_id: c4123248-836e-4f73-9fae-dfd7d78a4db6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.97362605
lat: 43.67018521666666
eave_height_m: 11.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002906
sculpt: sculpt.py
anchor:
  lon: -92.97362605
  lat: 43.67018521666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f6a79e164d3e57c01211fe45d0d54540895869f7503e57c01211fe45d0d54540ca8c124f513e57c08d5f7825c9d545405f4ce94f513e57c08ab4e8f8c3d545405902df23513e57c0a8b926eec2d54540ea10ee844d3e57c0d899e72dc3d54540f6a79e164d3e57c01211fe45d0d54540
  bbox:
  - -92.9737129
  - 43.6700113
  - -92.9734551
  - 43.6704185
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002906 — Paramount Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1920s Spanish Colonial Revival theatre, 2.5 stories concrete, red/tan brick front limestone trim, cream common brick sides/rear, shaped Baroque parapet stone coping, central window in ceramic-tile pseudo-Baroque field, triple-arched stone arcade below, two glazed-tile story bands (lower patterned squares/circles), offset-west entry double doors ticket office black marble, marquee (later). Photo viewed.

## Match decision

Named candidate score53.1 dist6.6m area861m2, margin24.4 over adjacent 816m2 block rejected. Deep theatre outline fits.
Chosen GERS `c4123248-836e-4f73-9fae-dfd7d78a4db6` v1, score 53.1, dist 6.6 m, area 861.2 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-92.97362605, 43.67018521666666), never the NRHP point [-92.97364781399995, 43.669953373000055].
Frame 19.57×45.91 m at 177.26°, front at +v, centre offset (-2.73, -3.46).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 11.5 m / total 14.5 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.55, 0.34, 0.26, 1], roof [0.25, 0.24, 0.23, 1], accent [0.82, 0.76, 0.62, 1], texture brick.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86002906 Paramount Theater

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: shaped Baroque parapet is barely readable — model is a flat-topped box with a thin front pyramid, losing the theatre's signature skyline
footprintProblem: none

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: 2.5-story Spanish Colonial Revival theatre, red/tan brick front with limestone trim, shaped parapet with stone coping, central window in ceramic-tile field, triple-arched arcade, two glazed-tile bands, offset entry and marquee. Model deep footprint, central tile panel, arcade arches, disc band, marquee slab and brick palette are present, but parapet shaping, tile patterning and marquee proportions are weak and side windows are invented regular openings on cream-brick sides.

Regression/detail check: Front discs/arches regular as documented; invented side rhythm is a minor regression. Silhouette parapet/marquee fail detail check — marquee present but signage absent, parapet not shaped.
