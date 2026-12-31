---
nrhp_ref: '93001210'
name: Blue Swallow Motel
state: new-mexico
county: quay
city: Tucumcari
address: 815 E. Tucumcari Blvd.
gers_id: 3e969a9e-8a70-4b77-aa0c-6684ef7ef723
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.71641905
lat: 35.17201768333333
eave_height_m: 3.8
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001210
sculpt: sculpt.py
anchor:
  lon: -103.71641905
  lat: 35.17201768333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008a22ff27daed59c0f72ae8ac05964140377d2c33dbed59c0dfe819b105964140bf1b1c36dbed59c09f758d9603964140cc9bc3b5daed59c075f6df94039641408ada47b8daed59c0528259fc01964140bb641c23d9ed59c0ac85a3f501964140c6850321d9ed59c0fe7dc6850396414062084a1bd8ed59c016c09481039641401a2bd615d8ed59c0c772011e07964140c60f3a8dd9ed59c0d9afe02307964140262f7c8ed9ed59c098ace52906964140f6622827daed59c056eb692c069641408a22ff27daed59c0f72ae8ac05964140
  bbox:
  - -103.7165046
  - 35.1719348
  - -103.7163138
  - 35.1720929
publishable: false
footprint_problem: split
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001210 — Blue Swallow Motel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Blue Swallow Motel: two one-story buildings, L-plan fourteen-unit motel with metal shed roof, pink stucco over hollow tile, shell designs, stepped parapet, garages between sleeping units, casement windows/doors with metal awnings; office/manager residence with flat overhanging roof, large fixed front windows and large vertical neon sign arching over parking.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `3e969a9e-8a70-4b77-aa0c-6684ef7ef723` v1, score 39.2, dist 0.8 m, area 219.7 m², sources OpenStreetMap; candidate 1: GERS `cf7c505b-786f-456c-9a36-5f382aa5f23c` v2, score 14.3, dist 25.7 m, area 531.0 m², sources OpenStreetMap, Microsoft ML Buildings.

Primary candidate 0 is office/residence, score 39.2, 0.8 m. Candidate 1 L-shaped footprint is included as motel wing; rejected larger duplicate/merged candidate 2.

Anchor = primary footprint ring vertex-mean (-103.71641905, 35.17201768333333), never the NRHP point
(-103.71638586799997, 35.171926976000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 3.8 m / total 6.4 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Office/residence is an oversized square block; large neon sign/swallows become tiny blue slab, pink stucco/shell designs/awnings absent.

Stage-5 changes: pink stucco; office given flat overhanging roof, stepped parapet and large fixed windows; shell-design discs between units; garage doors with slats alternating unit rhythm; awnings at every unit; enlarged neon sign with letter bars and swallow silhouettes on taller posts. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Neon sign rebuilt dominant: taller blue sign panel on two posts with large pale BLUE SWALLOW/MOTEL letter bars both faces and large swallow silhouettes above; unit/garage rhythm made explicit with alternating unit doors/windows, garage doors with panel lines, shell discs enlarged and awnings projected. Split/duplicate wing footprints remain. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: duplicate/merged motel-wing footprints; wing choice provisional. Neon swallows/lettering simplified; unit/garage rhythm is regularized.

## Judge reviews

None yet — awaiting independent judge.
