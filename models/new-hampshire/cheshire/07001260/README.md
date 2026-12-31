---
nrhp_ref: 1835696
name: Derby Shop--Goodnow Pail Factory--Holman & Merriman Machine Shop--L. A. Carpenter
  Machine Shop--Streeter Shop
state: new-hampshire
county: cheshire
city: Hinsdale
address: 63 Canal St.
gers_id: 0914e969-acba-4c36-b03a-51a2efae9bb0
overture_version: 4
status: held
lon: -72.4742099
lat: 42.7878977
eave_height_m: 8.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001260
sculpt: sculpt.py
anchor:
  lon: -72.4742099
  lat: 42.7878977
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004e3228895b1e52c0373811fdda644540fb61dfa95b1e52c0e43fee6cd9644540f1c5cd5f571e52c0c1dfd4acd86445404496163f571e52c013d8f73cda6445404e3228895b1e52c0373811fdda644540
  bbox:
  - -72.4743447
  - 42.7878624
  - -72.4740751
  - 42.787933
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-0): Chosen nearest 0914e969 score14.0
  dist26.0m area113m2 bbox22x7.8m: length/depth fit 8x3 bays and E-W street-parallel
  orientation; 15x8.9m candidate at 38.8m too short for 8 bays, rejected. 25-50m band
  but size/orientation/nearest convergence - identity_held... footprint fit 2 (JUDGE,
  mean 3.40 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-0): Chosen nearest 0914e969
    score14.0 dist26.0m area113m2 bbox22x7.8m: length/depth fit 8x3 bays and E-W street-parallel
    orientation; 15x8.9m candidate at 38.8m too short for 8 bays, rejected. 25-50m
    band but size/orientation/nearest convergence - identity_held... footprint fit
    2 (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001260 — Derby Shop--Goodnow Pail Factory--Holman & Merriman Machine Shop--L. A. Carpenter Machine Shop--Streeter Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text Section 7 read + Photos PDF p.1 viewed (east gable/clerestory from Canal St): 1837 3-story brick monitor/clerestory factory, 8-bay x 3-bay, faces south on north side of Canal St parallel to street, granite foundation, common-bond brick, four-tier corbelled cornice, side-gable slate clerestory roof wood clapboard clerestory with paired sliding 6-pane windows, corbelled interior brick chimneys at ridge ends + exterior rear chimneys, 12/12 front+west gable sash granite lintels, off-center front double door fifth bay, 1-story shed addition spanning west gable.

## Match decision

Chosen nearest 0914e969 score14.0 dist26.0m area113m2 bbox22x7.8m: length/depth fit 8x3 bays and E-W street-parallel orientation; 15x8.9m candidate at 38.8m too short for 8 bays, rejected. 25-50m band but size/orientation/nearest convergence - identity_held strongly. Identity: assumptive identity_held (26m, size/orientation convergence). Chosen GERS `0914e969-acba-4c36-b03a-51a2efae9bb0` v4,
score 14.0, dist 26.0 m, area 112.7 m², sources
Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.4742099, 42.7878977), never the NRHP point
(-72.47459167199997, 42.78807829800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at -3° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 8.6 m / total 11.6 m. Eave 8.6m/total 11.6m clerestory ridge from 3-story form + photo proportion; no Overture height used.

Stage 5 (fix, = candidate): identity/footprint still unproven (26.0m, score 14.0) -- no rematch in geometry; refit to 21.8x6.8m outline, wood-clapboard (pale trim) clerestory with paired narrow sliding sash (2/bay/side), stepped corbelled cornice bands, granite foundation band and banked south plinth.

## Judge reviews

# Judge review — 07001260 Derby Shop--Goodnow Pail Factory--Holman & Merriman Machine Shop--L. A. Carpenter Machine Shop--Streeter Shop
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity/footprint unproven: 26.0m away, score 14.0, 22x6.7m outline too shallow for an 8x3-bay shop — verify/rematch before trusting placement.
footprintProblem: unsure-match
Monitor/clerestory massing, 8-bay front, fifth-bay door, west shed addition and ridge-end plus rear exterior chimneys match Section 7 and photos.
Clerestory is modelled in brick wall material instead of wood clapboard, and its 8 wide windows replace the many paired sliding 6-pane sash in the photo.
Corbelled cornice is only a plain band; granite foundation and banked 3-story-front/2-story-rear section are not shown.
Window rhythm is regular with no regression, but footprint fit fails the pass bar on identity evidence.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity/footprint still unproven (26.0m away, score 14.0, 21.8x6.8m outline) — verify/rematch before trusting placement; no geometry fix can cure this.
footprintProblem: unsure-match
Improvement vs prior 3.00: pale wood-clapboard clerestory with paired narrow sliding sash (2/bay/side, regular, no regression), stepped corbelled cornice bands, granite foundation band and banked south plinth.
West shed addition still lacks its documented windows/doors, and the clerestory colour is unverified against the dark gable in the photo.
