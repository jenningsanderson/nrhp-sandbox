---
nrhp_ref: 425
name: Hamblet--Putnam--Frye House
state: new-hampshire
county: hillsborough
city: Wilton
address: 293 Burton Hwy.
gers_id: bd4b5ed4-284c-4cc9-a2c2-63050e27c365
overture_version: 4
status: finished
lon: -71.7903410125
lat: 42.8563438875
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000651
sculpt: sculpt.py
anchor:
  lon: -71.7903410125
  lat: 42.8563438875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000907351e394f251c06366fa809b6d4540baade3ae94f251c0a55bc0159a6d4540df02644392f251c0c9bbd9d59a6d4540911d650e93f251c09c3ef152a06d4540ea036e8294f251c061f82ddf9f6d4540e48b513294f251c0d38b35b79d6d45408e95f32098f251c0f767507e9c6d4540ee5811da97f251c0041c42959a6d4540907351e394f251c06366fa809b6d4540
  bbox:
  - -71.7905352
  - 42.8562648
  - -71.7901772
  - 42.8564552
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 00000651 — Hamblet--Putnam--Frye House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

c.1761 2.5-story 5x2-bay Georgian clapboard main house facing south, granite foundation, asphalt gable roof, pair of brick interior ridge chimneys, 6/6 sash with louvered blinds, centered entrance with fluted surround/sidelights/entablature; long 2-story ell behind east wall; single-story carriage-shed wing west set back from facade with porch and two shed openings. Photo 1 viewed (south/east, wing left). Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 6.0 m / total 8.8 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `bd4b5ed4-284c-4cc9-a2c2-63050e27c365` v4, score 27.5, dist 12.5 m,
area 291.9 m², sources Microsoft ML Buildings. assumptive identity_held: nearest candidate 12.5m, score 27.5; footprint plan itself converges exactly with nomination (main block SE, ell extending north at east, set-back carriage wing west) and next candidate 24.4m north is a separate outbuilding/barn mass. No address/name tag on footprint, hence assumptive.
Anchor = footprint ring vertex-mean (-71.7903410, 42.8563439), never the NRHP point
(-71.79049245799996, 42.85646017400006).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 11.9°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 00000651 Hamblet--Putnam--Frye House
Judge agent: separate judge
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Chimneys rendered near-black accent instead of brick; add louvered blinds and carriage-shed opening clarity.
footprintProblem: none
Main 5-bay 2.5-story block, east ell and set-back west carriage wing match Section 7/photo 1 plan and proportions; centered door with entablature box and steps present.
Openings regular: four sash pairs flanking center door, ell rhythm plausible; wing windows/doors overlap in rhythm and blinds absent.
White clapboard texture, dark asphalt gable, granite/dark foundation band correct in palette; brick chimneys wrong color.
Assumptive match scrutinized: 12.5 m/score 27.5 but footprint plan converges exactly (main SE, ell north-east, wing west) vs separate barn north; identity accepted, footprintProblem none.
