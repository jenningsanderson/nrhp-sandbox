---
nrhp_ref: 78000838
name: Hope Lutheran Church
state: colorado
county: custer
city: Westcliffe
address: 310 S. 3rd St.
gers_id: b5e753c9-6cc7-4806-9458-21fbeabf6851
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.46802600000001
lat: 38.13231033333333
eave_height_m: 6.5
total_height_m: 29.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000838.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000838.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000838
sculpt: sculpt.py
anchor:
  lon: -105.46802600000001
  lat: 38.13231033333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009b030473f45d5ac0ea3c2afeef104340a0c03bf9f45d5ac0ea3c2afeef104340a0c03bf9f45d5ac00abe69faec104340e3fdb8fdf25d5ac00abe69faec104340e3fdb8fdf25d5ac06de7fba9f11043409b030473f45d5ac06de7fba9f11043409b030473f45d5ac0ea3c2afeef104340
  bbox:
  - -105.468077
  - 38.132232
  - -105.467956
  - 38.132375
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000838 — Hope Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; tower height from text 96ft. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1917 rectangular handmade concrete-block church 35x75 ft facing east, brick quoins, cross-gabled roof, brick chimney west end, 96-ft tower with circular stained-glass window, barred belfry, cross-gabled belfry roof and cross; 14 stained-glass windows, 3 per side + large 3-panel window. Photo 1 viewed: tall spired tower.

## Match decision

Chosen GERS `b5e753c9-6cc7-4806-9458-21fbeabf6851` v2, score 29.1, dist 10.9 m,
area 152.4 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 10.9m assumptive; 2nd 13m 8.5x20.8 rejected on width (text 35ft=10.7m).
Anchor = footprint ring vertex-mean (-105.46802600000001, 38.13231033333333), never the NRHP point [-105.46791561199996, 38.13246830000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.6×15.8 m block on footprint axes (u at 0.0°,
   front at +v), gable_v roof, eave 6.5 m / total 29.3 m.
2. Openings/features: 3 front bays, 1 floor(s), features: tower cross arch chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.88, 0.82, 0.72, 1] roof [0.35, 0.35, 0.38, 1],
   texture concrete block. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 78000838 Hope Lutheran Church

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2/3/2/3.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Tower is a plain over-tall shaft with no legible spire, belfry stages, circular stained-glass window or cross-gabled belfry roof that dominate the photo; nave is truncated and cross-gable/quoins absent.
footprintProblem: footprint truncated: 10.6x15.8m vs text 10.7x22.9m, width matches, length ~7m short
