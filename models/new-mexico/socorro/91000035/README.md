---
nrhp_ref: '91000035'
name: Fitch, James Gurden, House
state: new-mexico
county: socorro
city: Socorro
address: 311 McCutcheon Ave.
gers_id: d05479e4-2236-42e2-9727-d146918d04d0
overture_version: 2
status: finished
held_reason: null
lon: -106.8951246
lat: 34.05526882
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000035
sculpt: sculpt.py
anchor:
  lon: -106.8951246
  lat: 34.05526882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000003a64b95b48b95ac0b9a7ab3b160741401657f0364ab95ac0fb3a151516074140c85d84294ab95ac096d7005b14074140c2b755b549b95ac090d2116514074140b17a76af49b95ac0d8b221a413074140cea78e554ab95ac08bb9b59613074140ec0555594ab95ac079341f21140741406eb3c23e4bb95ac019fed30d1407414033f735374bb95ac06182bf041307414027a83c154bb95ac020c143071307414033b21a014bb95ac08692246310074140e0e46d5b4ab95ac0d48b907010074140b665c0594ab95ac07527333910074140cf7c186b49b95ac0d45d7e4c10074140f8fbc56c49b95ac0b03fe48810074140ed3c3b2a48b95ac04b32bca31007414076f2333f48b95ac026506969130741404ca1986148b95ac0d2510e6613074140e77c676a48b95ac078be558d14074140822a244f48b95ac037fdd98f140741403a64b95b48b95ac0b9a7ab3b16074140
  bbox:
  - -106.8952176
  - 34.0551826
  - -106.8950296
  - 34.055366
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000035 — Fitch, James Gurden, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo south facade viewed. One-story brick side gable, gabled three-sided bay cutaway corners main south off-centre west decorative patterned shingles front gable, east of bay el flat porch four fluted Corinthian columns, segmental windows Italianate hoods, low stone wall, enlargements 1898-1913, white-painted brick asphalt roof.

## Match decision

Top candidate score 106 point-in 'Juan Gurden Fitch House' (James Gurden variant) 262.5m2; accepted.
Chosen GERS `d05479e4-2236-42e2-9727-d146918d04d0` v2, area 262.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89512460, 34.05526882), never the NRHP point (-106.89512975399998, 34.05525609000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.7×16.8 m frame (u at -87.2°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.9 m / total 6.2 m from nomination form and photo proportion.
Gaps/inference: Bay/porch within footprint. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Side/rear fenestration densified to three hooded segmental windows per wall, patterned-shingle gable given horizontal shingle courses, roof ridge lowered; white-brick colour via baseColorFactor, no diamond texture.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Side-gable roof with gabled three-sided bay off-centre west (patterned-shingle gable field, cutaway bay prism with pyramid cap) and el flat porch east of the bay on four columns with capitals and rail, replacing the hip slab and rear token porch; segmental Italianate-hood windows regular on wall planes. Remaining: patterned shingles as coloured field, enlargements simplified.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
