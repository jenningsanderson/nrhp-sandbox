---
nrhp_ref: 79000199
name: Currier Gallery of Art
state: new-hampshire
county: hillsborough
city: Manchester
address: 192 Orange St.
gers_id: 0a99beeb-d362-4c7b-9116-66ec6df74d4a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.45562910000001
lat: 42.99774459117647
eave_height_m: 9.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000199
sculpt: sculpt.py
anchor:
  lon: -71.45562910000001
  lat: 42.99774459117647
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000023000000c31b881b26dd51c04e0350d6b97f4540ecb13e2f26dd51c023980fadba7f4540d619845e24dd51c0ee6aa807bb7f45402fd516e824dd51c044faedebc07f4540335b689d27dd51c0a97ddf64c07f4540d40d147827dd51c05d8aabcabe7f45402d5679a727dd51c0f84e71c1be7f454009f3c3ad27dd51c063ebbe08bf7f454060cd5c3b2cdd51c0d41c6a25be7f4540ef703b342cdd51c057433dd8bd7f4540fbed467a2cdd51c00a4ad1cabd7f45409cfc169d2cdd51c0d48cfb45bf7f4540e831ca332fdd51c04b4dccc4be7f4540181527ad2edd51c036ad1402b97f45405fc4888e2edd51c048eaf307b97f4540e80654492edd51c0dee34c13b67f4540d1990f632ddd51c0434d9940b67f4540dd30c0f42cdd51c064a6fe8bb17f4540774e0efa2ddd51c082bfa959b17f454084b7ac672ddd51c0cc9df419ab7f4540205734e72add51c06d1ff296ab7f4540f0d297ef2add51c01fb0bcf5ab7f4540a982f68f2add51c0e9263108ac7f4540f04861832add51c0906b9e7eab7f45409985d10726dd51c0cc3b985eac7f4540e77e3d1526dd51c0f5728ef0ac7f4540a5338bab25dd51c07e288705ad7f45409f1793a325dd51c0b455eeaaac7f45405915e12623dd51c0bf171527ad7f4540e26b19ba23dd51c06f34db70b37f454094ced1f423dd51c04bba1c65b37f454023e5dd4724dd51c04333f4f4b67f45402ebb719c25dd51c0c054d8b1b67f454022f6aee625dd51c048fe60e0b97f4540c31b881b26dd51c04e0350d6b97f4540
  bbox:
  - -71.456006
  - 42.9974091
  - -71.4552705
  - 42.998075
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000199 — Currier Gallery of Art

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 3/3/3/4/2 = 3.0 HELD, merged footprint; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1927-29 Renaissance Revival limestone museum on granite base, barrel-tile roof, south entrance loggia screened by Tuscan columns/antae with flat denticulated entablature continuing as band above first-story casements, high blank attic wall, shallow rustication, eaves cornice; photo1 south facade viewed. Footprint includes later north wings, modelled lower than original south block.

## Match decision

confident: score108.6 dist0 area3108 point-in-footprint, whole-block museum; identity_held=false (later wings in footprint noted). Chosen GERS `0a99beeb-d362-4c7b-9116-66ec6df74d4a` v2, score 108.6,
dist 0.0 m, area 3108.2 m². Anchor = footprint ring vertex-mean
(-71.45562910000001, 42.99774459117647), never the NRHP point [-71.45571019799996, 42.99771029100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 7.0°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/columns/balustrade, tower/
   dormer/steps as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): 1927-29 south limestone block separated: low barrel-tile roof over south block only, entrance loggia genuinely recessed 2.5 m behind Tuscan columns and antae with doors on back wall; later north wings lowered, flat-roofed and plain with sparse windows instead of equal hip-roof blocks. Merged 3,108 m2 footprint still includes later wings — footprint fit remains limited.

Heights eave 9.0 m / total 11.0 m from nomination form and
photo proportion. Unseen elevations follow documented rhythm; gaps flagged in
match decision. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000199 Currier Gallery of Art
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Separate the 1927-29 south limestone block (low barrel-tile roof, recessed loggia) from later north wings instead of four equal hip-roof blocks filling the merged footprint.
footprintProblem: merged

South facade columns, entablature/band, casements, blank attic wall, limestone/terracotta palette and steps are present, but loggia is applied to the wall rather than recessed/screened by Tuscan columns and antae.
Barrel-tile roof becomes prominent hips over every block; later wings modelled lower still dominate and invent a whole-block historic massing.
Footprint identity is confident for the museum complex, yet 3,108 m2 merged later wings are too big for the nominated building, hence footprint fit 2.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Later north wings still fill the merged 3,108 m2 footprint and their terracotta flat slabs read as prominent roofs, not plain subordinate wings.
footprintProblem: merged
South block is now separated with low barrel-tile roof only over it and a genuinely recessed loggia behind Tuscan columns/antae; north wings are lowered and plainer than stage 3.
Barrel roof strips and terracotta wing slabs remain visually heavy, and south casement rhythm is sparse vs the photo.
Improvement vs prior 3.00, but footprint fit 2 keeps it HELD.
