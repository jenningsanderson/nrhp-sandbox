---
nrhp_ref: '91000033'
name: Cortesy, Anthony, House
state: new-mexico
county: socorro
city: Socorro
address: 327 McCutcheon Ave.
gers_id: 787a5e84-c3da-4076-a295-fed11be192e4
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.89634581
lat: 34.05514663
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000033
sculpt: sculpt.py
anchor:
  lon: -106.89634581
  lat: 34.05514663
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000008fa8505db95ac0d471eb2411074140112510655eb95ac051c1e10511074140c42ba4575eb95ac02ea97fb50f0741400b372a815eb95ac07b46c77a0f074140470ac09a5eb95ac0402e162b0f074140c487c89f5eb95ac00a1b54d10e074140b84fd88f5eb95ac02806ed7a0e074140e2a0736d5eb95ac0e7e84c350e074140bef8a23d5eb95ac0abfead090e074140231dd4345eb95ac0edabbc2e0d07414077c2a6295db95ac047dd184c0d074140e202d0285db95ac0ffe89b340d074140603e59315cb95ac09adb734f0d074140cb958b425cb95ac01c8645fb0e07414071a94a5b5cb95ac06e92d563110741402a0e56525db95ac03fe0264811074140008fa8505db95ac0d471eb2411074140
  bbox:
  - -106.8964004
  - 34.0550898
  - -106.896252
  - 34.0552182
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 91000033 — Cortesy, Anthony, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo south/west viewed. Two-story light-buff brick low front-gable intersecting side wing flat rear, two-story porches south main screened + west enclosed small panes, west two-story three-sided bay triangular roof panels, large 1/1 rough stone sills/lintels, standing-seam metal roof bracketed eaves, low stone wall, largest brick residence McCutcheon only two-story remaining.

## Match decision

REASSIGNED to candidate 3 named 'Anthony Cortsey House' 160.8m2 dist33.5m; top 'Chambon House' and Bursum candidates are neighbouring houses, rejected. Footprint small (porches/bay outside), flagged.
Chosen GERS `787a5e84-c3da-4076-a295-fed11be192e4` v3, area 160.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89634581, 34.05514663), never the NRHP point (-106.89664997499995, 34.05541298300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.8×13.3 m frame (u at 93.8°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 6.8 m / total 9.4 m from nomination form and photo proportion.
Gaps/inference: Footprint excludes porches; modelled within it. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Screened porch solid dark slabs removed: both storeys rebuilt as open screen bays (posts, rails, thin mullions, light transom strip only); west enclosed porch likewise opened with posts/rail instead of a solid accent wall.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

West two-story three-sided bay with triangular pyramid roof panels, south two-story screened porch (screen panels between posts at both levels) and west enclosed porch with glazed panels, intersecting side wing with flat rear, large 1/1 windows regular both floors with string course and bracketed eaves. Remaining: footprint excludes porches/bay (kept, porches modelled outside it as before), standing-seam pattern not modelled.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
