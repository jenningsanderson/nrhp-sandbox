---
nrhp_ref: 08001009
name: Spruce Lodge
state: colorado
county: rio-grande
city: South Fork
address: 29431 W. US Hwy. 160
gers_id: ddb2a60e-5d8b-4d6e-b3d3-8d5b6a00faee
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.623907025
lat: 37.6726345
eave_height_m: 6.5
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001009
sculpt: sculpt.py
anchor:
  lon: -106.623907025
  lat: 37.6726345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075b6db89eda75ac02dacc0351cd64240685e0ebbefa75ac0a5b448241bd64240f7a864a5eea75ac01ffd8a9015d64240ce609d74eca75ac0a7f402a216d6424075b6db89eda75ac02dacc0351cd64240
  bbox:
  - -106.624007
  - 37.6725331
  - -106.6238071
  - 37.6727359
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001009 — Spruce Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; complex main lodge only. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1927 main lodge rectangular 40x91ft log hipped asphalt roof wide overhanging eaves boxed cornices, 2 brick chimneys, white daubing square-notched corners, concrete basement, two-story full-width south porch round posts 5 steps rail balustrade; Chalet/woodshed excluded. Photo 1 viewed (trees).

## Match decision

Chosen GERS `ddb2a60e-5d8b-4d6e-b3d3-8d5b6a00faee` v1, score 90.0, dist 0.0 m,
area 243.9 m², name None, sources ['OpenStreetMap']. point-in score90.
Anchor = footprint ring vertex-mean (-106.623907025, 37.6726345), never the NRHP point [-106.62388545499999, 37.672666795000055].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.7×12.3 m block on footprint axes (u at 107.2°,
   front at +v), hip roof, eave 6.5 m / total 8.8 m.
2. Openings/features: 6 front bays, 2 floor(s), features: porch chimney balcony.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.33, 0.24, 1] roof [0.25, 0.24, 0.26, 1],
   texture log. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 08001009 Spruce Lodge

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed (trees); Chalet/woodshed excluded.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Two-story full-width south porch with round posts/balustrade, log construction with white daubing and wide eaves not legible; length truncated vs text and complex reduced to main block.
footprintProblem: footprint 19.7x12.3m vs text 27.7x12.2m truncated length
