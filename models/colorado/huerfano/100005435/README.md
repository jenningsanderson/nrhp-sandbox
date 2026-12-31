---
nrhp_ref: 100005435
name: Smith, Edwin L. Building
state: colorado
county: huerfano
city: La Veta
address: 300 South Main St.
gers_id: 8d9b17ac-c9f8-4ea9-b1f6-d08e312e5245
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.00872747999999
lat: 37.508657619999994
eave_height_m: 7.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005435.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005435.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005435
sculpt: sculpt.py
anchor:
  lon: -105.00872747999999
  lat: 37.508657619999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a0c959338d405ac056c9117c1dc1424074c23a4492405ac0bb044c851dc14240f13f434992405ac0b23a281719c142409af5189b8c405ac05e0ebbef18c14240dcb694988c405ac009d0a56e1dc14240a0c959338d405ac056c9117c1dc14240
  bbox:
  - -105.0089286
  - 37.5085735
  - -105.0085813
  - 37.5087134
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005435 — Smith, Edwin L. Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): no digitized nomination; inferred commercial form; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (none (not digitized))

Nomination not digitized (cached placeholders). Edwin L. Smith Building, 300 S Main La Veta, point-in 465m2 15.3x30.6m. Two-story brick commercial block, flat parapet roof is INFERENCE.

## Match decision

Chosen GERS `8d9b17ac-c9f8-4ea9-b1f6-d08e312e5245` v1, score 90.0, dist 0.0 m,
area 464.9 m², name None, sources ['OpenStreetMap']. point-in score90.
Anchor = footprint ring vertex-mean (-105.00872747999999, 37.508657619999994), never the NRHP point [-105.00861099999997, 37.50861100000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.6×15.3 m block on footprint axes (u at 179.6°,
   front at +v), flat roof, eave 7.0 m / total 7.8 m.
2. Openings/features: 4 front bays, 2 floor(s), features: parapet.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.25, 0.24, 0.26, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 100005435 Smith, Edwin L. Building

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. No NPS photos (not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/2.5/2.5/2.5/3.5 = 2.70
Verdict: HELD
Largest discrepancy: No digitized nomination; two-story brick commercial block with flat parapet is inference from name/footprint only and cannot be verified against text/photos.
footprintProblem: none known; point-in 465m2, form unverified
