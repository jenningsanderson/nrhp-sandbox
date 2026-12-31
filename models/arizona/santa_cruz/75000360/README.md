---
nrhp_ref: '75000360'
name: Kitchen, Pete, Ranch
state: arizona
county: santa_cruz
city: Nogales
address: 3.5 mi. N of Nogales off U.S. 89
gers_id: 2483f242-6274-425b-ab7c-e203e8d7a102
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.95495915
lat: 31.40245468
eave_height_m: 3.2
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000360
sculpt: sculpt.py
anchor:
  lon: -110.95495915
  lat: 31.40245468
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ba85ae4420bd5bc003ab8f2c05673f404397cba120bd5bc00b04a67801673f40686215ca1dbd5bc0fba42435fe663f40864dae731dbd5bc047ee44a401673f4045d4e9e51cbd5bc07dbf870101673f400f09dffb1bbd5bc0a11ae54f0a673f40e09ee74f1bbd5bc06c7dec8909673f40b7ac0cf41abd5bc0edabbc2e0d673f40ea82b0091fbd5bc050d54ede11673f401abf95911fbd5bc059068b790c673f40f0879fff1ebd5bc0125ac5d10b673f40790ceab61fbd5bc0397cd28904673f40ba85ae4420bd5bc003ab8f2c05673f40
  bbox:
  - -110.9551167
  - 31.4023164
  - -110.9547701
  - 31.4026164
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000360 — Kitchen, Pete, Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text description + Photos 1,3 viewed. 5-acre ranch complex: adobe stronghold with flat dirt roof and defensive parapet, two added wings, reconstructed original adobe house west, replica Kino chapel, cemetery/corral/smokehouse. Photo 1: long adobe stronghold front with tile-roofed porch/veranda, small openings, wing at right. Only the stronghold+wings mass in the matched footprint is modelled.

## Match decision

Chosen GERS `2483f242-6274-425b-ab7c-e203e8d7a102` v2, score 37.0, dist 3.0 m,
area 568.6 m², sources OpenStreetMap, Microsoft ML Buildings. Score37.0 dist3.0m area568.6m2, margin 29.9 over 283.9m2 neighbour; irregular outline is the stronghold+wings complex, modelled as main block + lower wing within it, openings on those walls only.
Anchor = footprint ring vertex-mean (-110.95495915, 31.40245468), never the NRHP point
(-110.95514762199997, 31.402363339000033).

## Model / stages / palette / heights

1. Massing: main adobe stronghold block flat parapet roof + lower rear wing.
2. Openings/features: small door/windows on exposed stronghold front segments and sides.
3. Refinement: tile porch shed along front, parapet band, chimney.
5. Fix round (stage-5): two slabs broken into tall parapeted stronghold + stepped lower east/front wings; tile-roofed porch/veranda made prominent (deep shed roof, beam, 7 columns) across the front with a second porch on the front wing; unevidenced chimney removed. Chapel/cemetery/corral remain outside modelled footprint, flagged. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-13,11] v[-14,0] m, u at 161.5°),
not on the full footprint bounding box. Heights eave 3.2 m / total 3.9 m:
Total 3.9m matches Overture height 3.88m; eave 3.2m parapet photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 75000360 (independent, az2-0 Santa Cruz)

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: two oversized flat-roofed rectangular slabs replace the stronghold-and-wings complex and the tile-roofed front porch/veranda is underplayed
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-75000360.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Adobe colour and parapet are plausible and openings are suitably small, but massing is generic, porch shed/columns are token, and chapel/cemetery/corral/reconstructed house are outside the modelled footprint. 568.6m2 complex footprint does not map cleanly to the two slabs. Detail check: no invented signage; chimney is not clearly evidenced.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 568.6m2 stronghold-and-wings complex still reads as stepped flat-roofed slabs and chapel/cemetery/corral/reconstructed house remain outside the modelled footprint
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Tall parapeted stronghold, stepped wings and prominent tile porch/veranda with columns improve stage-3, and the unevidenced chimney is gone. Adobe colour/small openings plausible, but massing remains generic and complex extent unresolved.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
