---
nrhp_ref: 94001013
name: Palace Hotel
state: colorado
county: conejos
city: Antonito
address: 429 Main St.
gers_id: fe0e6d77-374e-40c2-96f0-5a393330bfb6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.00910565
lat: 37.07555908333333
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001013.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001013.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001013
sculpt: sculpt.py
anchor:
  lon: -106.00910565
  lat: 37.07555908333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003d5eedcd94805ac07d6a0602ae89424023e29cc797805ac07765170cae894240414063cb97805ac074fc06dca989424024b726dd96805ac0b5bd82d9a9894240622937f691805ac026039bcea9894240090fe4ea91805ac006f2ecf2ad8942403d5eedcd94805ac07d6a0602ae894240
  bbox:
  - -106.0092648
  - 37.0754946
  - -106.0089061
  - 37.075624
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001013 — Palace Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1890 two-story late-19th-c commercial hotel rectangular, stuccoed/painted brick, east facade 7 bays sandstone columns (5 original recessed center entry +2 addition), display windows clerestories, dentil cornice, 2nd story quarry-faced sandstone/tan brick. Photo 1 viewed: stone-front 2-story hotel.

## Match decision

Chosen GERS `fe0e6d77-374e-40c2-96f0-5a393330bfb6` v2, score 25.0, dist 97.9 m,
area 448.1 m², name Palace Hotel, sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECT nearest shared SPMDTU footprint 8.2m; named Palace Hotel 448m2 dist97.9m name-sim1.00, NPS point offset.
Anchor = footprint ring vertex-mean (-106.00910565, 37.07555908333333), never the NRHP point [-106.00889883499997, 37.07650384900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.8×14.1 m block on footprint axes (u at 179.6°,
   front at +v), flat roof, eave 7.6 m / total 8.4 m.
2. Openings/features: 7 front bays, 2 floor(s), features: parapet canopy arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.72, 0.66, 0.58, 1] roof [0.45, 0.22, 0.18, 1],
   texture sandstone/brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 94001013 Palace Hotel

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Quarry-faced sandstone east front with arched parapet element, dentil cornice and display-window/clerestory storefronts simplified to tan block, red roof slab and canopy; 7-bay rhythm partly present.
footprintProblem: none known
