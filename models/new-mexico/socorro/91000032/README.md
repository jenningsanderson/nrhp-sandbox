---
nrhp_ref: '91000032'
name: House at 303 Eaton Avenue
state: new-mexico
county: socorro
city: Socorro
address: 303 Eaton Ave.
gers_id: abfd11a2-a881-4b15-b1e4-4b4cb0baae66
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.8979345
lat: 34.05543934
eave_height_m: 4.0
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000032
sculpt: sculpt.py
anchor:
  lon: -106.8979345
  lat: 34.05543934
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000dba1067877b95ac0840ab37515074140d6636c3274b95ac089db57d416074140bed9e6c674b95ac0b134f0a31a0741407181ba3775b95ac0224cf6741a074140d6a24ff575b95ac0eaded4511f0741407ce184f876b95ac0ea549ee51e07414017c0ef3a76b95ac022c2bf081a0741407bf5f1d077b95ac01dd7755e19074140996ac1e677b95ac088cfe7ed19074140335afdc778b95ac06afef38f190741404b85c2b178b95ac0ff05820019074140f7668aef7ab95ac0b8fd9710180741408cca3ca87ab95ac078e62f3e16074140807edfbf79b95ac0e9b57e9f160741402d697baa79b95ac03cfc90121607414022ef0b9e78b95ac02444f98216074140750470b378b95ac03c3e100f1707414087e8c6aa77b95ac0fa06cb7d17074140b139628877b95ac06c38769a160741404c2c3aa377b95ac048beb78e16074140dba1067877b95ac0840ab37515074140
  bbox:
  - -106.8981284
  - 34.0553424
  - -106.8977171
  - 34.0556433
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000032 — House at 303 Eaton Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo east facade viewed. One-story adobe two sections face east extend north/south front line: main south symmetrical centre-hall truncated hip Territorial/Victorian, north linear flat-roof Spanish-Pueblo wing; portal entire main front white chamfered posts scrolled brackets corner posts, low centre gable round vent, four Territorial windows two each side central entrance molded crowns, dark brown wood, asphalt truncated hip cresting fleur-de-lys, two symmetrical Victorian brick chimneys, north wing flat corrugated metal multiple doors irregular metal casements.

## Match decision

Top candidate 'Abeytia Aniceto House' 478.2m2 dist10.4m complex outline fits two-section property; accepted, name is alternate owner. Flagged merged sections.
Chosen GERS `abfd11a2-a881-4b15-b1e4-4b4cb0baae66` v2, area 478.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89793450, 34.05543934), never the NRHP point (-106.89768284799999, 34.05557738400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.8×30.2 m frame (u at 14.1°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 4.0 m / total 6.2 m from nomination form and photo proportion.
Gaps/inference: Section split approximate within merged footprint. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: North and west wings demoted (trim, lower) against the main truncated-hip block (ridge lowered), north wing given west-face doors/windows and canales so it no longer reads blank.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Two sections rebuilt on the footprint outline: main south section with truncated hip (flat crest) and north wing flat-roofed with parapet (no hip on the north wing), low west rear arm; portal the entire main east front with posts/brackets, low centre gable with round vent, four Territorial windows with molded crowns two each side of the central entrance, and north-wing doors/casements on its east wall. Remaining: merged two-section footprint kept, cresting/fleur-de-lys simplified.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
