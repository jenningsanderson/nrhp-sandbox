---
nrhp_ref: 87001288
name: National Hotel--Wolff Building
state: colorado
county: custer
city: Westcliffe
address: 201 Second St.
gers_id: 6dcf03bf-0724-4af4-b2ee-fae75940a6ac
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.4683
lat: 38.1347225
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001288
sculpt: sculpt.py
anchor:
  lon: -105.4683
  lat: 38.1347225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003eb48f15fc5d5ac0529d0e643d1143405323f433f55d5ac09f3a56293d11434083a7902bf55d5ac0bceb6cc83f1143406d382c0dfc5d5ac06e4e2503401143403eb48f15fc5d5ac0529d0e643d114340
  bbox:
  - -105.468511
  - 38.134679
  - -105.468089
  - 38.134766
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001288 — National Hotel--Wolff Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; rear addition within footprint rectangle. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1887 two-story Romanesque Vernacular brick hotel, rusticated stone front, high front parapet with stone cap + triangular name element, stone pilasters/beltcourse, recessed center entrance flanked by 8-ft windows, segmental arches, 5-ft second-floor windows, flat 4/12 corrugated-metal roof, 2-story frame rear addition c.1900, 3 second-floor windows each side. Photo 1 viewed.

## Match decision

Chosen GERS `6dcf03bf-0724-4af4-b2ee-fae75940a6ac` v2, score 23.7, dist 16.3 m,
area 326.9 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 16m assumptive, 327m2 corner commercial block.
Anchor = footprint ring vertex-mean (-105.4683, 38.1347225), never the NRHP point [-105.46849930799999, 38.134538906000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.8×36.8 m block on footprint axes (u at 178.8°,
   front at +v), flat roof, eave 7.6 m / total 8.4 m.
2. Openings/features: 3 front bays, 2 floor(s), features: parapet arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.72, 0.66, 0.58, 1] roof [0.35, 0.35, 0.38, 1],
   texture stone/brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 87001288 National Hotel--Wolff Building

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/2.5/2.5/3/3.5 = 2.90
Verdict: HELD
Largest discrepancy: Rusticated stone west front (recessed arched center entry flanked by tall arched windows, pilasters, beltcourse, triangular parapet element) is not legible; render reads as a long blank tan block with sparse side windows and a heavy flat roof slab.
footprintProblem: none known; rear addition absorbed in footprint rectangle
