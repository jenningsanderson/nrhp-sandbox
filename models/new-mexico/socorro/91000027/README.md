---
nrhp_ref: '91000027'
name: Garcia, Juan Nepomuceno, House
state: new-mexico
county: socorro
city: Socorro
address: 108 Bernard St.
gers_id: d2b8ad50-c21a-417c-8421-c47668d443a5
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.8930028
lat: 34.05820296
eave_height_m: 3.8
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000027
sculpt: sculpt.py
anchor:
  lon: -106.8930028
  lat: 34.05820296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000020000001600000059a2b3cc22b95ac03dd68c0c72074140c421c08e24b95ac096abc4e17107414094b42ca924b95ac0406daf60760741407d618d0e23b95ac0cf55a98f76074140366d10f722b95ac0f9d4569176074140359b221b23b95ac03feb75e679074140c7e358cd29b95ac05d1ec6ff78074140265fbf162ab95ac06323b5f578074140bb7aba5f2ab95ac0fee77aec78074140563f80562ab95ac0e14ad12577074140f61f3e552ab95ac0d5b6bccd7607414038e1b9522ab95ac0e164767176074140d3776d252ab95ac0aae0a6f56d0741403ea18d122ab95ac0681f2bf86d074140261aa4e029b95ac0e59c33fd6d074140f750ecb229b95ac0631a3c026e0741407abcda9b29b95ac02159c0046e07414053c59e8724b95ac00fd4298f6e0741408260449124b95ac027309dd66d07414077a4558822b95ac045d37e106e0741400c923ead22b95ac02594be107207414059a2b3cc22b95ac03dd68c0c7207414005000000a441c01028b95ac0c0e8f2e670074140f151353028b95ac06415809076074140cf25660726b95ac0114537b1760741408115f1e725b95ac002d8800871074140a441c01028b95ac0c0e8f2e670074140
  bbox:
  - -106.8932113
  - 34.0580395
  - -106.8927327
  - 34.0584076
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000027 — Garcia, Juan Nepomuceno, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo west/south facades viewed. One-story flat-roof adobe rectangle of rooms around open interior courtyard placita, 20in walls, long Territorial portal entire main west facade chamfered posts, tall 2/2 windows assortment doors lights/sidelights, 1886 Sanborn rectangle single-file rooms placita, some openings closed/new, added rooms enclosed some placita, two small rear corner additions, faces west former plaza south of Juan Jose Baca House.

## Match decision

Top candidate score 55.2 name 'Juan Nepomuceno Garcia House' dist3.5m area 1209.3m2 merged placita complex; accepted, modelled as courtyard ring. Opera House footprint north rejected (separate ref).
Chosen GERS `d2b8ad50-c21a-417c-8421-c47668d443a5` v3, area 1209.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89300280, 34.05820296), never the NRHP point (-106.89281327599997, 34.05826749400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.0×40.1 m frame (u at -175.4°, front W), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.8 m / total 4.4 m from nomination form and photo proportion.
Gaps/inference: Placita partly enclosed in reality; ring simplified. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Placita openings enlarged throughout (west tall windows/doors and courtyard openings), later east/north/south ranges demoted to 3.3m trim so the west portal range dominates the merged complex.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Long Territorial portal rebuilt the entire main west facade at full depth with thirteen chamfered posts, corbel blocks, rail and a viga-end row; tall 2/2 windows and doors alternating on the west wall plane; parapeted flat roofs per courtyard range and courtyard-facing openings on the inner ring walls. Remaining: merged placita complex footprint kept, some placita enclosure by later rooms simplified.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
