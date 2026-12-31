---
nrhp_ref: '86001142'
name: Gymnasium
state: arizona
county: mohave
city: Kingman
address: First St.
gers_id: bb0bee0e-1593-4ca2-a0c6-f7ca23b269ee
overture_version: 2
status: finished
held_reason: null
lon: -114.05845925
lat: 35.19157155
eave_height_m: 6.8
total_height_m: 9.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001142
sculpt: sculpt.py
anchor:
  lon: -114.05845925
  lat: 35.19157155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000031d9d369b8835cc002b6285888984140033c0e28c0835cc0a87e94c789984140c709b88cc0835cc06f788bd1849841401bc3f759c0835cc09efc27c9849841403233d879c0835cc0e79ab80b83984140d143c8d4b8835cc09a03a9b98198414031d9d369b8835cc002b6285888984140
  bbox:
  - -114.0586273
  - 35.1914589
  - -114.0581307
  - 35.1917047
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001142 — Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1936 WPA Moderne gymnasium 200x90ft 1 story concrete brick stucco, lamella roof (only lamella roof in Kingman) flush parapet, multi-lite awning windows, double metal doors, Art Deco geometric design at entry, unique buttresses, rear addition, part of high-school complex. Form+photo read/viewed.

## Match decision

Chosen GERS `bb0bee0e-1593-4ca2-a0c6-f7ca23b269ee` v2, score 90.0, dist 0.0 m,
area 978.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score90 dist0 area978.4m2; margin 65. Lamella barrel approximated by shallow hip.
Anchor = footprint ring vertex-mean (-114.05845925, 35.19157155), never the NRHP point
(-114.05836111099995, 35.191510391000065). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.8×22.8 m block on footprint axes (u at -6.4°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): shallow hip replaced by a segmented lamella barrel vault with stepped arched gable ends, flush parapet, enlarged Deco entry piers/panel. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 6.8 m / total 9.4 m from form stories + photo proportion.
Palette wall [0.8, 0.76, 0.68, 1] / roof [0.52, 0.5, 0.47, 1] / accent [0.36, 0.31, 0.26, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001142 Gymnasium (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2/3/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: signature lamella (barrel) roof is approximated by a shallow hip — the defining feature is absent
footprintProblem: none

## Critique
200x90 ft scale, buttresses, Deco entry block/piers and multi-lite awning rhythm are present and point-in identity is defensible, but the only lamella roof in Kingman must read as a curved barrel vault, not a hip. Flush parapet/Deco geometric entry detail also weak.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: segmented lamella strips and Deco entry detail remain simplified; multi-lite rhythm generic
footprintProblem: none

### Critique
Shallow hip replaced by a segmented lamella barrel vault with stepped arched gable ends, flush parapet and enlarged Deco entry piers/panel: the defining curved roof now reads in render at 200x90 ft scale with buttresses and point-in identity. This is the signature feature the stage-3 model lacked.

### Regression / detail check
Vs stage-3: major silhouette improvement, no window regression. Barrel strips are a documented-form approximation, not added ornament; entry piers/panel checked against form/photo.
