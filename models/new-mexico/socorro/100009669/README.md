---
nrhp_ref: '100009669'
name: Biavaschi Saloon-Capitol Bar
state: new-mexico
county: socorro
city: Socorro
address: 110 Plaza Street
gers_id: 14853962-a057-45b2-9e39-56e8ee9b8598
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized; substitute descriptions labelled
lon: -106.89249372
lat: 34.05707441
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009669.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009669.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009669
sculpt: sculpt.py
anchor:
  lon: -106.89249372
  lat: 34.05707441
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e5ae6f711eb95ac030f9fab5500741406742380b20b95ac09bafed4850074140efdaef9a21b95ac0c5a464de4f074140e32fd23021b95ac0a4c684984b0741404489963c1eb95ac0c121af624c07414020e1c50c1eb95ac0515898744a0741401b553ce41cb95ac0f8b072c34a0741406e2585c31cb95ac0c82cd6cb4a0741401bdf72501db95ac095d810775007414008cd09351eb95ac02437d439500741404489963c1eb95ac0cb8fae88500741409dd1fb6b1eb95ac01256197c50074140e5ae6f711eb95ac030f9fab550074140
  bbox:
  - -106.8926761
  - 34.0569597
  - -106.8923806
  - 34.0571506
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized; substitute descriptions labelled
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009669 — Biavaschi Saloon-Capitol Bar

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Nomination Text+Photos NOT digitized (placeholder PNG). Substitute: NM HPD/Capitol Bar/NM Magazine: 1896 Giovanni Biavaschi saloon, east end of Socorro plaza, native stone/brick/adobe, brick front facade with large segmental-arched windows, decorative brick panels, soldier-course and mouse-tooth brickwork in entablature, interior two-business plan (grocery/saloon, billiard/card room).

## Match decision

Top candidate score 90.0 point-in-footprint, area 391.6m2 complex outline; accepted. Footprint likely includes rear additions/brewery; modelled as one parapeted block, flagged.
Chosen GERS `14853962-a057-45b2-9e39-56e8ee9b8598` v3, area 391.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89249372, 34.05707441), never the NRHP point (-106.89254099999994, 34.05705100000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.2×21.3 m frame (u at 189.2°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 4.6 m / total 5.4 m from nomination form and photo proportion.
Gaps/inference: No nomination digitized; bay count/height inferred from substitute descriptions + Overture height 4.62m; provisional. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Rear additions/brewery demoted (3.7/3.9m to 2.9/3.1m, lower parapets) so the parapeted brick front block dominates the 391.6m2 complex; rear/side arched openings enlarged and a rear door added.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Split the single flat slab into a parapeted brick front block and lower rear additions; six large segmental-arched front windows grouped around a centre double door on the actual front wall plane, decorative brick panels, soldier-course trim and mouse-tooth dentil row in the entablature, and a raised sign panel with letter ticks above the door. Remaining: nomination still not digitized (substitute sources), footprint still includes rear additions/brewery complex, bay count inferred.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
