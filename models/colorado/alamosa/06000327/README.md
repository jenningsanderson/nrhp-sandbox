---
nrhp_ref: 1573079
name: Mt. Pleasant School
state: colorado
county: alamosa
city: Alamosa
address: Jct. of Cty Rd. 3 S and Rd. 103 S
gers_id: e835eee2-a297-4e60-aac3-f05119838fab
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.9842617
lat: 37.531306225
eave_height_m: 4.0
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000327
sculpt: sculpt.py
anchor:
  lon: -105.9842617
  lat: 37.531306225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006159c40bfd7e5ac0634337fb03c44240663ed642ff7e5ac02887aaf303c44240e9c0cd3dff7e5ac0ada580b4ffc34240e4dbbb06fd7e5ac053a236bbffc342406159c40bfd7e5ac0634337fb03c44240
  bbox:
  - -105.9843299
  - 37.531241
  - -105.9841935
  - 37.5313715
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000327 — Mt. Pleasant School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1911 one-room rural school main 38.5x27.5ft +8x23ft west extension, stone foundation beige stucco quarry stone trim beltcourse/lintels, moderately pitched hipped standing-seam metal roof overhanging eaves exposed rafters, open belfry SW corner. Photo 1 viewed: stucco hip-roof school belfry tower.

## Match decision

Chosen GERS `e835eee2-a297-4e60-aac3-f05119838fab` v2, score 63.0, dist 0.0 m,
area 171.9 m², name Mount Pleasant School, sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in+name score63.
Anchor = footprint ring vertex-mean (-105.9842617, 37.531306225), never the NRHP point [-105.98425327099994, 37.531240997000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.3×11.9 m block on footprint axes (u at 90.4°,
   front at +v), hip roof, eave 4.0 m / total 6.0 m.
2. Openings/features: 3 front bays, 1 floor(s), features: belfry porch steps.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.88, 0.82, 0.72, 1] roof [0.25, 0.24, 0.26, 1],
   texture stucco/stone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 06000327 Mt. Pleasant School

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Open belfry at SW corner is a small stub behind an oversized hip roof; stone trim/beltcourse, exposed rafters and west extension articulation not legible.
footprintProblem: footprint includes extension rectangle
