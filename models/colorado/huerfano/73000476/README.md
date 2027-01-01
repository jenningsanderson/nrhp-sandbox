---
nrhp_ref: 73000476
name: Huerfano County Courthouse and Jail
state: colorado
county: huerfano
city: Walsenburg
address: 400 Main St.
gers_id: 4e927a3a-5d1c-4a75-8624-f7b7fa7bc486
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.78203735
lat: 37.62482824166667
eave_height_m: 8.0
total_height_m: 27.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000476
sculpt: sculpt.py
anchor:
  lon: -104.78203735
  lat: 37.62482824166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e19ba6cf0e325ac01491065cfccf424010ecf82f10325ac04401367bfbcf4240cf5ec7c90e325ac035c291f6f5cf4240db85e63a0d325ac0c9c3e7f3f6cf424041930e200d325ac08878358af6cf4240a10040040b325ac0e64c24e2f7cf42403cf3171f0b325ac093d8ff4af8cf42402bbc708c09325ac07ad8b04bf9cf42406c49a2f20a325ac08a1755d0fecf42406b436a7f0c325ac01f95acd4fdcf42409af5189b0c325ac0489e9042fecf4240104e55eb0e325ac03d9aeac9fccf4240e19ba6cf0e325ac01491065cfccf4240
  bbox:
  - -104.782238
  - 37.6246937
  - -104.7818328
  - 37.6249638
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000476 — Huerfano County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; jail building excluded. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Two-story symmetrical coursed-stone courthouse, central pedimented wing, hipped roof, 90-ft square tower with pyramidal roof/finial at center of main facade, open porch with stone columns forming second-floor balcony in tower; adjacent 2-story stone jail with square tower NOT modelled separately. Photo 1 viewed: tall central clock tower.

## Match decision

Chosen GERS `4e927a3a-5d1c-4a75-8624-f7b7fa7bc486` v2, score 57.8, dist 2.7 m,
area 652.0 m², name Huerfeno County Courthouse, sources ['OpenStreetMap', 'Microsoft ML Buildings']. named score57.8 dist2.7m.
Anchor = footprint ring vertex-mean (-104.78203735, 37.62482824166667), never the NRHP point [-104.78183321399996, 37.62476882100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.4×23.2 m block on footprint axes (u at 22.0°,
   front at +v), hip roof, eave 8.0 m / total 27.4 m.
2. Openings/features: 5 front bays, 2 floor(s), features: tower porch arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.72, 0.66, 0.58, 1] roof [0.35, 0.35, 0.38, 1],
   texture stone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 73000476 Huerfano County Courthouse and Jail

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2/3.5/3 = 2.80
Verdict: HELD
Largest discrepancy: Central 90-ft tower is a plain shaft with no pyramidal roof/finial, pedimented wing, open porch/balcony or arched detail dominating the photo; adjacent jail omitted, hip roof reads as flat slab.
footprintProblem: footprint may include courthouse only; jail adjacent unmodelled
