---
nrhp_ref: '82000220'
name: Lowell School
state: idaho
county: ada
city: Boise
address: 1507 N. 22nd St.
gers_id: 87c7c01a-e364-4984-9a26-de15878e56b8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2239002625
lat: 43.63414445
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000220
sculpt: sculpt.py
anchor:
  lon: -116.2239002625
  lat: 43.63414445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000766e0db4f0e5dc0d240e20d1fd14540198cb6cf4f0e5dc05bbadd2637d145404b451960550e5dc06df7bc2c37d1454075c4c661550e5dc05d983be933d14540d5fdadae540e5dc0c8d864e833d1454010ba3ab6540e5dc0e151746e24d1454098079f9c570e5dc03550cf7124d145405646239f570e5dc0a3bc45161fd145400766e0db4f0e5dc0d240e20d1fd14540
  bbox:
  - -116.224098
  - 43.6337602
  - -116.2236213
  - 43.6344963
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000220 — Lowell School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"large two-and-a-half brick stone low hipped roof wide eaves paired brackets, pair hipped dormers, arched entrances either side main facade left in portico, basement window band, two banks five large windows both floors, hipped addition right, one-story/two-story addition south end flat roof stepped gable bow window". Photo facade/addition.

## Match decision

Point-in chosen 87c7c01a v2 score90 dist0 area2240m2 merged original+additions+north wing, hence too-big; original south block and additions inset with plinth, north wing demoted flat block.
Anchor = footprint ring vertex-mean (-116.2239002625, 43.63414445), never the NRHP point
(-116.22406269599998, 43.63379192900004).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 8.6 m / total 11.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.56, 0.34, 0.26, 1], roof [0.4, 0.38, 0.36, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Addition chronology compressed; brackets as eave band.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: merged outline lets a huge blank north wing dominate the original school block
footprintProblem: too-big

Original brick block with low hipped roof, paired dormers, arched entrances, basement band and window banks is recognisable from the front. Additions are compressed, rear and wing elevations are blank tan slabs, brackets are only an eave band, and the too-big footprint caps the verdict.

Fix round (stage-5, one round, scores/verdict unchanged): north wing pulled inside east strip and rebuilt in brick with window banks on west/east/north, parapet and basement bands (no blank tan slab); south addition brick with openings; eave brackets added. Too-big cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: merged outline lets the long north wing dominate the original school block
footprintProblem: too-big

Candidate byte-identical to stage-5. Original brick block with low hipped roof, paired dormers, arched entrances, basement band and window banks, plus brick fenestrated north wing/additions and eave brackets verified, no blank tan slab; too-big footprint caps the verdict at HELD.
