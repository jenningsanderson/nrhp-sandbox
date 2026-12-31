---
nrhp_ref: '01000406'
name: Clark--Robidoux House
state: kansas
county: wallace
city: Wallace
address: 4th St.
gers_id: 670ec3ff-f979-440b-9817-aad658a6cd0d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; score 12.2 dist 27.8m, size convergence only
lon: -101.59430915
lat: 38.91581805
eave_height_m: 4.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000406
sculpt: sculpt.py
anchor:
  lon: -101.59430915
  lat: 38.91581805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ca862740a6659c017e7b9cf3b7543402afeef880a6659c06720e05a37754340ead21ade076659c00def833d377543402c7d8dc9076659c0beb55db23b7543406ca862740a6659c017e7b9cf3b754340
  bbox:
  - -101.594393
  - 38.9157483
  - -101.5942253
  - 38.9158878
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; score 12.2 dist 27.8m, size convergence only
  sculptor_agent: d25f214a-7771-4765-8e16-73aa24455f7c
  judge_agent: 8aeb3918-cebe-450b-83a8-64b4b02f9ec3
  fix_agent: e848a3b1-cd2c-4b5b-b193-53d2331f43e5
  rejudge_agent: fc733223-fb15-443a-82ec-89ee56b0bb63
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000406 — Clark--Robidoux House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (south front). c.1880 centered-gable Gothic Revival, 43x44 ft, faces south, truncated hipped roof with widow's walk, three south gables (larger center, arched triple window), tongue-and-groove siding on stone foundation, center porch with copper roof/balustrade, flanking one-story window bays, rear pent additions, brick chimney on north ell. Pale siding, patterned shingle roof in photo.

## Match decision

Chosen by convergence, identity_held: score 12.2, dist 27.8 m, area 213.4 m2, bbox 14.5x15.4 m vs documented 13.1x13.4 m plus rear additions; margin 12.2 over score-0 neighbours 135+ m away. Below score>=34 and dist<=25 m thresholds, flagged honestly; no competing building near the NRHP point.
Anchor = footprint ring vertex-mean (-101.59430915, 38.91581805), never the NRHP point
(-101.59435208199994, 38.91550040900006).

## Model / stages / palette / heights

1. Massing: 14.1x15.0 m footprint block, truncated hip, widow's-walk deck, rear pent additions. 2. Openings: south porch/bays, arched gable windows, regular side/rear rhythm (unseen elevations inferred). 3. Refinement: copper porch/bay roofs, balustrades, stone foundation band, chimney, steps. Palette pale cream siding / weathered gray-brown shingle / verdigris-copper accent. Heights eave 4.9 / total 8.6 m from photo proportion. Gaps: side gables simplified to front/rear, porch arch spandrels and lettering not modelled. Mapillary not used; NPS text/photos sufficient.

5. Stage-5 fix (round 2, `rounds/stage-5.gltf` = candidate): main block modelled at documented 43x44 ft (13.2x13.6 m) centred in oversize footprint; south/north/east/west gables now flush in facade plane breaking the eave (not inset dormers), centre south gable with documented arched triple window; brick chimney in warm roof material. Regression vs stage-3: porch/bays/widow's walk unchanged, no added complexity without evidence.

## Judge reviews

# Judge review — 01000406

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: south gables read as inset dormers under an over-dominant truncated hip instead of flush centered gables breaking the eave, and the center gable has a single arched window not the documented arched triple window
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Independent judge, stage-3 candidate.gltf render compared with nomination Section 7 and cached photos; sculpt.py not edited.

Evidence: Section 7 + south-front photo (cache-ks1-1 clark-ph-01) vs render-01000406. Truncated hip, widow's-walk rail, center porch with balustrades, flanking one-story bays and arched windows are present, but gable bodies sit back from the facade, east/west elevation gables are missing (only south three + north one), side window rhythm is inferred regular, and the brick chimney is wall-material. Pale siding/gray-brown shingle/verdigris copper palette is plausible; render wall texture is washed out so WALL=[0.88,0.84,0.74] was checked in code. Footprint identity_held (score 12.2, 27.8 m) and 14.5x15.4 m bbox exceeds documented 43x44 ft before porch/bays project beyond it. Regression/detail: windows regular, no statue/spire confusion; widow's-walk and porch rails correct in silhouette, signage none documented.

## Re-judge — stage-5 (independent)
Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: gables now break the eave on all elevations with centre arched triple window, but in render they still read as boxy protruding dormer bodies with flat cheeks rather than flush centered gables in the facade plane, under an over-dominant truncated hip
footprintProblem: too-big

Order massing/openings/features/materials/footprint. Stage-5 render vs Section 7 + south photo: documented 13.2x13.6 m block centred in oversize identity_held footprint (score 12.2/27.8 m), porch/bays/widow's walk/balustrades retained, brick chimney now warm roof material. Pale siding/gray shingle/verdigris copper plausible. Regression vs stage-3: no added complexity without evidence, windows regular, no statue/spire confusion; gable-cheek silhouette remains weak detail.
