---
nrhp_ref: '74001210'
name: Garcia Opera House
state: new-mexico
county: socorro
city: Socorro
address: Terry Ave. and California St.
gers_id: 81095f95-ae00-4e85-a7db-9d6d9d2dff46
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.89236522
lat: 34.0583788
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001210
sculpt: sculpt.py
anchor:
  lon: -106.89236522
  lat: 34.0583788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f4b1fba20b95ac0b6bfb33d7a07414084413e8d20b95ac03a96d28e760741407c9d2f5118b95ac081cccea277074140534c947318b95ac0c76c24647b0741401f4b1fba20b95ac0b6bfb33d7a074140
  bbox:
  - -106.8926225
  - 34.0583056
  - -106.8921092
  - 34.0584531
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001210 — Garcia Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + Photos viewed (interior proscenium/truss, exterior SE corner). Long rectangular adobe, pitched roof, open-trussed roof spanning 40ft interior, foyer added later at different roof level, six framed double-windows in three sets along north/south walls divided by paneled double doors with transoms, stage one-third of floor.

## Match decision

Candidate 0 named 'Juan Nepomuceno Garcia Opera House' 587.3m2, 47x14.8m fits 40ft-wide hall; score only 19.5 because NRHP point 37.9m east (plaza corner). Accepted by name+size; adjacent Republican Party footprint is later foyer, not modelled.
Chosen GERS `81095f95-ae00-4e85-a7db-9d6d9d2dff46` v3, area 587.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89236522, 34.05837880), never the NRHP point (-106.89173223499995, 34.05837431300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.8×12.7 m frame (u at -175.2°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 5.2 m / total 7.6 m from nomination form and photo proportion.
Gaps/inference: Foyer separate footprint excluded; exterior photo shows plain adobe walls, openings regularised. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Documented double-window/door sets rebuilt at readable scale (windows 1.35 to 2.0m wide, 0.7-4.3m; doors 1.9 to 2.6m wide) on both long walls, pilaster strips and string course between sets, roof ridge lowered 7.6 to 7.0m with tighter overhang.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Documented fenestration at scale: three sets of paired double windows divided by paneled double doors with transoms on both long walls, all on the actual wall planes and regularly grouped; gable-end vents/windows and eave brackets added. Remaining: later foyer is a separate footprint and still excluded, exterior openings regularised from text where photo is plain.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
