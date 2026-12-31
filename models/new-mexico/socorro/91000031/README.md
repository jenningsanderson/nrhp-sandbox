---
nrhp_ref: '91000031'
name: Hilton, August Holver, House
state: new-mexico
county: socorro
city: Socorro
address: 601 Park St.
gers_id: a94a8c88-1278-471b-8b25-816b61e2e110
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.89403749
lat: 34.05170135
eave_height_m: 3.9
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000031
sculpt: sculpt.py
anchor:
  lon: -106.89403749
  lat: 34.05170135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005c1c3ae235b95ac004d48a259b0641401a89d00836b95ac09120a68e9f064140baed8c0038b95ac06d78d55e9f06414001cb000638b95ac01f65c405a0064140adc909c938b95ac0eaad26f49f064140a19119b938b95ac02614c7269e06414007126ff838b95ac014d7e7209e06414042a0e9db38b95ac099373dde9a0641405c1c3ae235b95ac004d48a259b064140
  bbox:
  - -106.8941022
  - 34.0516012
  - -106.8939138
  - 34.0517585
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000031 — Hilton, August Holver, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo east facade viewed. 1912 A.H. Hilton 1.5-story bungalow interlocking concrete block cast cut-stone, side gable exposed rafters extends over porch entire main facade, central low shed dormer three paired windows small balcony railing, second walls under side gables stuccoed gray, porch low block wall four square posts raised bases, central door sidelites, sets of three long narrow windows six-pane uppers, rear one-story shed porch west, block garage NW.

## Match decision

Top candidate score 37.7 name 'August Holver Hilton House' dist20.6m 254.4m2; accepted.
Chosen GERS `a94a8c88-1278-471b-8b25-816b61e2e110` v2, area 254.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89403749, 34.05170135), never the NRHP point (-106.89374594499998, 34.05149016000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.1×16.8 m frame (u at 93.2°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.9 m / total 6.8 m from nomination form and photo proportion.
Gaps/inference: Dormer balcony simplified. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Roof ridge lowered 6.8 to 6.15m with tighter overhang, exposed rafter tails added under both eaves, triple windows widened with trim hoods.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Side-gable bungalow restored (ridge along the house, stuccoed gable fields, exposed rafter brackets) instead of a hip slab; full front porch under the extended roof slope with square posts on raised block bases and low block wall; central shed dormer with three paired windows and balcony rail; central door with sidelites flanked by triple long narrow windows. Remaining: rear shed porch/garage omitted.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
