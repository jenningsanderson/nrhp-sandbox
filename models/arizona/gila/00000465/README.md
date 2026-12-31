---
nrhp_ref: '00000465'
name: Soderman Building
state: arizona
county: gila
city: Miami
address: 55 Chisholm
gers_id: 270cffdc-1dc1-4d4e-b0a9-5afca985e6bd
overture_version: 2
status: held
held_reason: 'identity reassigned: nearest square rejected, chosen outline matches
  25x75ft'
lon: -110.87213977
lat: 33.39886215
eave_height_m: 6.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000465
sculpt: sculpt.py
anchor:
  lon: -110.87213977
  lat: 33.39886215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009b649a9fd1b75bc092b06f2711b34040e2c8a8d7d2b75bc00a2fc1a90fb3404083e04ca7d0b75bc02a2c02ad0ab34040721cd36ecfb75bc0b2adb02a0cb340409b649a9fd1b75bc092b06f2711b34040
  bbox:
  - -110.8722438
  - 33.3987633
  - -110.8720357
  - 33.398961
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity reassigned: nearest square rejected, chosen outline matches
    25x75ft'
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000465 — Soderman Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1917-21 two-story reinforced-concrete two-part commercial block, 25x75 ft, plaster facade, storefront display windows flanking entry plus stair entry, two pairs 1/1 windows above, concrete copings at parapet and between stories, flat roof behind parapet. Photos viewed.

## Match decision

Chosen GERS `270cffdc-1dc1-4d4e-b0a9-5afca985e6bd` v2, score 23.2, dist 16.8 m,
area 178.9 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Rejected nearest 551m2 square (merged/other); chosen 178.9m2 outline is 8.6x21.4m, matching documented 25x75ft (7.6x22.9m), dist 16.8m.
Anchor = footprint ring vertex-mean (-110.87213977, 33.39886215), never the NRHP point [-110.87238187199995, 33.39881672800004].
Identity flag: identity_held: reassigned by size convergence.

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.6×21.0 m block on footprint axes (u at 36.4°, front at +v), flat roof.
2. Openings/features: 2 floor(s), 4 front bays, 6 side bays, rect openings per Section 7/photos.
3. Refinement: awning, band, steps as documented; lettering not modelled.

Heights eave 6.8 m / total 7.4 m from nomination form and photo proportion.
Palette wall [0.78, 0.74, 0.68, 1], roof [0.45, 0.43, 0.4, 1], texture concrete. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 00000465 Soderman Building

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Invented regular two-storey window rhythm on both long side walls, where nomination/photos show largely blank uncovered concrete, and storefront read as two doors rather than display windows flanking entries.
footprintProblem: none

## Critique
- Massing/roof 4/5, openings/bays 3/5, features 3/5, materials/color 4/5, footprint fit 4/5.
- Invented regular two-storey window rhythm on both long side walls, where nomination/photos show largely blank uncovered concrete, and storefront read as two doors rather than display windows flanking entries.

## Regression / detail check
Front upper pairs and parapet/inter-storey copings are present and regular; no signage/statue/dormer invented. Awning/band do not replace the documented storefront glazing. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.
