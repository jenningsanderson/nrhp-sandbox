---
nrhp_ref: 525106
name: Smiley Junior High School
state: colorado
county: la-plata
city: Durango
address: 1309 E 3rd Ave.
gers_id: 1a2698cb-0719-43a0-bbc8-27ffdba83272
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87698651818182
lat: 37.2775349
eave_height_m: 10.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001462
sculpt: sculpt.py
anchor:
  lon: -107.87698651818182
  lat: 37.2775349
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000a728f27f22f85ac03288b43286a34240f2fb485b26f85ac04ff74bd587a3424093077d4427f85ac0766f456282a34240139d651621f85ac0ee7d05c47fa342407eaf7cf120f85ac0acd0f69e80a34240e59d9ed21cf85ac060afb0e07ea34240693a3b191cf85ac08dc5803683a34240a3bc45161ff85ac0f8a34d7a84a34240e555e7621df85ac0c30fcea78ea34240ebb6faa01df85ac0c942cfc18ea34240ae1c10d720f85ac010d5ef1d90a34240a728f27f22f85ac03288b43286a34240
  bbox:
  - -107.8773967
  - 37.2773095
  - -107.876715
  - 37.2778356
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

# 02001462 — Smiley Junior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Mission Revival 3-story brick junior high, concrete foundation, primary entrance south, east entries, flat/asphalt roof. Photo 1 viewed: long light-brick block, arched openings, curved Mission parapet elements.

## Match decision

Chosen GERS `1a2698cb-0719-43a0-bbc8-27ffdba83272` v2, score 25.0, dist 15.0 m,
area 1691.6 m², name Smiley Cafe, sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 15m assumptive named Smiley Cafe (current use).
Anchor = footprint ring vertex-mean (-107.87698651818182, 37.2775349), never the NRHP point [-107.87665947099998, 37.27766989500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.6×39.7 m block on footprint axes (u at 165.2°,
   front at +v), flat roof, eave 10.5 m / total 11.5 m.
2. Openings/features: 9 front bays, 3 floor(s), features: parapet arch steps.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.62, 0.36, 0.28, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 02001462 Smiley Junior High School

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Mission Revival curved parapet elements and arched primary entrance not legible; model is a near-square 3-story block under a shallow red pyramid roof, plan complexity flattened.
footprintProblem: footprint 1692m2 complex rectangle
