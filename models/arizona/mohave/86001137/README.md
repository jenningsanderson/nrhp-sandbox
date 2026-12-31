---
nrhp_ref: '86001137'
name: Desert Power & Water Co., Electric Power Plant
state: arizona
county: mohave
city: Kingman
address: Bounded by AT & SF RR tracks, Spillway Ln., Park and First Sts.
gers_id: 549385c3-447d-461f-8fed-f66c4af4905e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.0589413
lat: 35.18910328
eave_height_m: 7.8
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001137
sculpt: sculpt.py
anchor:
  lon: -114.0589413
  lat: 35.18910328
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000f50eb743c3835cc0272955473398414097f2107cc2835cc02a3009bc38984140eddd7aa8c8835cc0e87cc2233b984140879c082cca835cc0c912e7f230984140cb5e5be4c3835cc0710168942e984140f50eb743c3835cc02729554733984140
  bbox:
  - -114.0592146
  - 35.1889215
  - -114.0587454
  - 35.1893048
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001137 — Desert Power & Water Co., Electric Power Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1907-08 Desert Power & Water electric power plant, 1 story cast-in-place concrete, steep gable iron-truss corrugated-metal roof open metal-covered gable ends, double-hung 1/1+4/4 segmental-arch windows long+short, double entry south, stepped-back concrete ornament. Now Arizona Route 66 Museum reuse. Form+photo read/viewed.

## Match decision

Chosen GERS `549385c3-447d-461f-8fed-f66c4af4905e` v2, score 90.0, dist 0.0 m,
area 1249.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score90 dist0 area1249.6m2 named museum reuse; margin 67. Visitor Center candidate rejected.
Anchor = footprint ring vertex-mean (-114.05894130, 35.18910328), never the NRHP point
(-114.05900057199995, 35.189002292000055). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.8×35.4 m block on footprint axes (u at -12.9°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): steep-gable power-plant hall modelled long and tall within the merged square footprint, later museum additions lowered front/back, segmental-arch hall windows on hall walls, stepped gable-end ornament. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 7.8 m / total 12.4 m from form stories + photo proportion.
Palette wall [0.72, 0.68, 0.62, 1] / roof [0.5, 0.48, 0.46, 1] / accent [0.3, 0.27, 0.24, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001137 Desert Power & Water Co., Electric Power Plant (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: near-square 35.8x35.4 m footprint/roof loses the long steep-gable power-plant hall
footprintProblem: merged

## Critique
Segmental-arch windows and double south entry are attempted and museum-reuse identity is named/point-in, but steep iron-truss gable, open metal gable ends and stepped concrete ornament do not read; roof pitch is far too shallow over a merged-looking square plan including later museum additions.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: near-square merged footprint with low museum additions still dilutes the long power-plant hall; stepped gable ornament is boxy
footprintProblem: merged

### Critique
Steep-gable hall modelled long and tall within the merged square footprint, later additions lowered front/back, segmental-arch hall windows on hall walls and stepped gable-end ornament now give the industrial hall real presence; named/point-in museum-reuse identity is defensible. Open metal gable ends/iron-truss character and concrete ornament remain simplified.

### Regression / detail check
Vs stage-3: major massing/opening improvement, arch rhythm regular. Low addition volumes and boxy stepped ends are the regression risk; no invented chimney/dormer detail.
