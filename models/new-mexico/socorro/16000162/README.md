---
nrhp_ref: '16000162'
name: San Miguel Church
state: new-mexico
county: socorro
city: Socorro
address: 403 El Camins Real St., NW
gers_id: 90777e4e-9b1c-4d6e-ad64-53c23293ff5c
overture_version: 2
status: finished
held_reason: null
lon: -106.89380535
lat: 34.06049023
eave_height_m: 7.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000162
sculpt: sculpt.py
anchor:
  lon: -106.89380535
  lat: 34.06049023
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000180000004436902e36b95ac01a19e42ec207414073a087da36b95ac01aebd10ac20741400e654dd136b95ac0f6e6dc92c1074140a3df089c36b95ac0924149dcbe0741400247020d36b95ac081327cfabe0741404af663ee35b95ac058b9066cbd07414002ff4a9d36b95ac0c3cb1d47bd074140afd2dd7536b95ac0888b9246bb074140b51f84db35b95ac035bb4967bb0741400807d6cc35b95ac065598baaba074140c1b6346d35b95ac0594fadbeba074140d4b430b033b95ac07720a11cbb07414040b9122631b95ac03b1c5da5bb07414046d50a2e31b95ac02969b40bbc0741404cc3f01131b95ac03ba69311bc0741408e2be40030b95ac0c3899e4abc074140d01a722230b95ac016b0d3febd0741406a0d4a3d30b95ac0f101cb5bbf07414028bc5f6031b95ac080608e1ebf0741406f0c01c031b95ac08c6a6c0abf0741407a80385934b95ac07570557ebe0741405074b8b134b95ac0c62ef603c307414073d1353836b95ac0ccd7c0b1c20741404436902e36b95ac01a19e42ec2074140
  bbox:
  - -106.893973
  - 34.0603841
  - -106.8935549
  - 34.0606389
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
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

# 16000162 — San Miguel Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 read; Photos NOT digitized. c.1821 thick adobe walls tapering 5ft to 3-4ft, massive front buttresses, cruciform plan, shallow south transept, extended north side chapel (1880s), nave gable-front sheet-metal roof, taller hip over crossing/apse, c.1933 Spanish Colonial Revival facade, arched parapet, twin three-stage square towers with domes+metal crosses, Gothic entrance, arched stained-glass window above, rondel, two arched stained-glass windows each nave side.

## Match decision

Top candidate score 107.1 point-in-footprint, name 'San Miguel de Socorro', area 580m2; accepted. Offices/rectory candidates rejected (not in nomination).
Chosen GERS `90777e4e-9b1c-4d6e-ad64-53c23293ff5c` v2, area 580.0 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-106.89380535, 34.06049023), never the NRHP point (-106.89377599999995, 34.06041000000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.5×27.2 m frame (u at 187.3°, front W), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 7.5 m / total 11.5 m from nomination form and photo proportion.
Gaps/inference: Photos not digitized; tower/dome heights from text proportions; campo santo not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Tower domes rebuilt larger on drums (r2.05 cone to r2.45 dome-cone to 14.2m), buttresses deepened/widened in two steps, arched parapet tiers raised with trim coping, facade pilaster strips added.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Twin towers rebuilt as substantial three-stage square towers (stage bands, arched openings, larger domes and crosses) instead of thin tokens; stepped buttresses, arched stepped parapet, Gothic entrance with tall stained arch and rondel on the facade plane, and paired tall arched nave windows on the actual nave walls. Remaining: nomination photos not digitized, tower/dome heights from text proportions, campo santo not modelled.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
