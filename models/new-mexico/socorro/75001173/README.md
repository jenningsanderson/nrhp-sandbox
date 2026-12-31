---
nrhp_ref: '75001173'
name: Illinois Brewery
state: new-mexico
county: socorro
city: Socorro
address: Neal Ave. and 6th St.
gers_id: 52255c86-fc37-4351-a8a7-3b3f55dd689e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.89094494
lat: 34.06274644
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001173
sculpt: sculpt.py
anchor:
  lon: -106.89094494
  lat: 34.06274644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000dafdcf0605b95ac0702eb4290d0841409d21664007b95ac06b9f8ec70c084140b594e29906b95ac0f908466f02084140e64cc92805b95ac0932930ae020841404583143c05b95ac05d1036e103084140fe1e060404b95ac028b5bc17040841409323f83a04b95ac07903cc7c07084140c8d7f91205b95ac0e415e35707084140bce4243905b95ac0a8678bb50908414027e0320205b95ac0a2629cbf09084140d40fea2205b95ac0839fddc60b084140bc8800f104b95ac0531b41cf0b084140dafdcf0605b95ac0702eb4290d084140
  bbox:
  - -106.8910676
  - 34.0625743
  - -106.8908701
  - 34.0629017
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001173 — Illinois Brewery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo facade viewed. Four contiguous sections: one-story stone office north, two-story brew house, three-story stone centre section, two-story ice factory south (plastered adobe first floor stone-faced west, frame/corrugated-iron second), slender paired windows vertical order west wall slight arches, saddle roof two-story, flat single-story, slant metal wash house, large doors + loading platform.

## Match decision

Top candidate 'Hammel Museum' dist 7.3m score 32.7 (museum occupies brewery), area 426.8m2 narrow 35.8x17.1m; accepted as nearest<=25m with identity convergence. Footprint may omit east rear extensions, flagged.
Chosen GERS `52255c86-fc37-4351-a8a7-3b3f55dd689e` v1, area 426.8 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-106.89094494, 34.06274644), never the NRHP point (-106.89085760499995, 34.06289641700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.1×15.1 m frame (u at -84.0°, front W), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 7.0 m / total 10.5 m from nomination form and photo proportion.
Gaps/inference: Section heights stepped per text/photo; east extensions not in footprint. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Four sections materially differentiated (stucco-trim section, stone wall sections, corrugated accent cladding with vertical ribs on the ice-factory section), roof ridges lowered, arched windows widened.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Four sections stepped at their documented heights (one-story office flat/parapeted, two-story brew house and three-story centre gabled, ice factory shed roof with corrugated cladding panel on its upper west wall); slender paired arched windows in vertical order per section and floor on the west wall plane below each eave (none floating above roofs), large doors, loading platform with canopy posts, and a sign panel with letter ticks. Remaining: footprint may omit east rear extensions, section boundaries approximate within the merged outline.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
