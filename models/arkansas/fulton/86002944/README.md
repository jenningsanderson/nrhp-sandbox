---
nrhp_ref: '86002944'
name: Saint Andrew's Episcopal Church
state: arkansas
county: fulton
city: Mammoth Spring
address: AR 9
gers_id: f96d4644-24b9-4d82-aabd-4db8c44511b7
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -91.5327167
lat: 36.49485805
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002944
sculpt: sculpt.py
anchor:
  lon: -91.5327167
  lat: 36.49485805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000082830717e256c0ba47db9d5a3f42409f6dda311ae256c04a84fc22573f42403bc20e0819e256c0d5a18966543f42409cd6b7dd15e256c0446568e1573f42400082830717e256c0ba47db9d5a3f4240
  bbox:
  - -91.5328488
  - 36.4947632
  - -91.5325846
  - 36.4949529
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002944 — Saint Andrew's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1888 Gothic Revival wood-frame church, rectangular plan, native stone foundation/half-basement north, vertical board-and-batten siding, composition shingle steep gable roof, brick chimneys piercing centre of east and west slopes. Front facade double-door entry, three pointed-arch casement windows above (centre taller, transom-like); east/west sides identical four evenly spaced 2/2 pointed-arch double-hung windows; rear north single triangular gable casement + basement door/window. Moved c.1920 to Sixth/Main, orientation changed. Text PDF; Photos PDF not digitized. Wall colour not stated, pale inference.

## Match decision

Chosen GERS `f96d4644-24b9-4d82-aabd-4db8c44511b7` v2, score 17.3, dist 22.7 m,
area 234.2 m², sources OpenStreetMap, Microsoft ML Buildings. nearest score 17.3 dist 22.7m area 234.2m2 OSM+ML diagonal rectangle on Mammoth Spring grid; rival c4e31967 27.9m NE similar size with ML height 7.1m - identity_held, nearest chosen, rival explicitly noted. Front taken as SW (-u) end per diagonal grid.
Anchor = footprint ring vertex-mean (-91.53271670, 36.49485805), never the NRHP point
(-91.53278713199995, 36.49512864900004).

## Model / stages / palette / heights

1. Massing: footprint 21.0×11.2 m, model 18.0×9.6 m within it on footprint axes (u at 34.3°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.
5. Judge fix (HELD 3.2, footprint too-big/identity unverified): massing shrunk within chosen 21.0x11.2 m footprint to 18.0x9.6 m, eave 4.2->4.6 m, total 8.0->8.6 m for steeper Gothic proportions; no documented dimensions and rival footprint 27.9 m NE remain flagged identity_held. Awaiting separate re-judge.

Eave 4.6m/total 8.6m (stage-5) steep Gothic gable from description; ML height 3.5m disregarded, rival footprint height noted in match. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 86002944 Saint Andrew's Episcopal Church

Scores: 3/4/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: Chosen 21.0x11.2 m / 234.2 m2 footprint with a rival similar rectangle 27.9 m NE makes identity and scale unverified; the long low walls under a steep roof read oversize for the documented rectangular Gothic church.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: Section 7 text, Photos PDF not digitized. Steep composition-shingle gable, stone foundation, front double door with three pointed-arch windows above (centre taller), four pointed-arch windows each side, rear triangular gable window plus basement door/window, and brick chimneys piercing both roof slopes are all modelled. Vertical board-and-batten and wall colour are not legible (pale beige inference). Regression/detail: pointed windows regular, slope chimneys correct silhouette, no tower/dormer/signage invented.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.

## Re-judge (stage-5 fix)

Final scores: 4/4/4/3/2 = 3.4
Verdict: HELD
Largest discrepancy: Proportions improved at 18.0x9.6 m with steeper gable, but no documented dimensions and a rival similar rectangle 27.9 m NE leave identity/scale unverified; vertical board-and-batten/wall colour remain illegible pale inference.
footprintProblem: too-big

Regression check vs stage-3: candidate.gltf = rounds/stage-5.gltf, re-rendered; massing shrunk within 21.0x11.2 m footprint, eave/total raised for Gothic proportions. Front double door + three pointed-arch windows (centre taller), four pointed-arch windows/side, rear triangular window/basement openings and both slope chimneys retained; no tower/dormer/signage invented.
