---
nrhp_ref: '82003327'
name: Aragon House
state: new-mexico
county: socorro
city: Magdalena
address: 2nd and Oak Sts.
gers_id: cec28b28-eb21-40a5-80c0-f80ee2d2f71e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.2455195
lat: 34.11525923
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003327
sculpt: sculpt.py
anchor:
  lon: -107.2455195
  lat: 34.11525923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000027b0ef79b4cf5ac09269238dc00e4140f728b748b5cf5ac0c6e63e94c30e4140b9d3e7b4b8cf5ac02ce63114c10e4140e95a20e6b7cf5ac063a93f0cbe0e414027b0ef79b4cf5ac09269238dc00e4140
  bbox:
  - -107.2456486
  - 34.1151748
  - -107.2453904
  - 34.1153436
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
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

# 82003327 — Aragon House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 (Magdalena MRA sheet) + photo view NW viewed. NW corner Second/Oak, 1.5-story stucco adobe stone foundation, cross-gable roof front gable bell-cast, fishscale shingles gables, veranda across front round posts spindle balustrade, two doors classicized molding/transom under veranda, front double-hung stained-glass top sash, three small windows front gable.

## Match decision

REASSIGNED to candidate 1 named 'Aragon House' exact 235.7m2 dist48m; NRHP point is intersection/rounded NW of house, nearer unnamed footprints rejected. Wikipedia coord 34.11528,-107.24556 falls at named footprint. Flagged.
Chosen GERS `cec28b28-eb21-40a5-80c0-f80ee2d2f71e` v2, area 235.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.24551950, 34.11525923), never the NRHP point (-107.24597957799995, 34.115614282000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.1×11.2 m frame (u at 23.7°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.6 m / total 6.6 m from nomination form and photo proportion.
Gaps/inference: Bell-cast/fishscale simplified. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Hip/gable roof mass reduced (ridges 6.4/6.6 to 5.7/6.1m, tighter overhang) and side/rear fenestration densified to three larger windows per wall.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Cross-gable roof restored (main ridge along the house, projecting bell-cast front gable with flared overhang instead of a plain hip/gable slab), fishscale gable field with three small gable windows, veranda with round posts and spindle rail, and two doors plus stained-glass-top-sash windows under the veranda on the actual front planes. Remaining: fishscale pattern as a coloured gable field, stained glass as accent panels.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
