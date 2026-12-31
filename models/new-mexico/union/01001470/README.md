---
nrhp_ref: '01001470'
name: Eklund Hotel
state: new-mexico
county: union
city: Clayton
address: 15 Main St.
gers_id: a14adf3b-f399-42b3-9b9b-cac916d6af89
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.184842175
lat: 36.451789325
eave_height_m: 11.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001470
sculpt: sculpt.py
anchor:
  lon: -103.184842175
  lat: 36.451789325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ee62f5a2d1cb59c072a36da1d039424040f9bb77d4cb59c0b4739a05da394240eb92cc45d7cb59c0568b3ed5d7394240cf9c9a70d4cb59c0a87ae871ce394240ee62f5a2d1cb59c072a36da1d0394240
  bbox:
  - -103.1850142
  - 36.4516127
  - -103.1846702
  - 36.451966
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001470 — Eklund Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Three-story sandstone hotel, rectangular, flat roof, symmetrical second/third-floor 1/1 windows with stone sills/lintels, second-story porch on steel posts with shed canopy, irregular first-floor dining/saloon openings, metal cornice and centered pediment dated 1905, large roof signs.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `a14adf3b-f399-42b3-9b9b-cac916d6af89` v1, score 44.8, dist 11.0 m, area 618.7 m², Overture name 'Eklund Hotel Historic Site', sources OpenStreetMap.

Named Eklund Hotel Historic Site, score 44.8, 11.0 m from point; rectangular footprint fits hotel block.

Anchor = primary footprint ring vertex-mean (-103.184842175, 36.451789325), never the NRHP point
(-103.18458489899996, 36.451750866000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 116° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 11.0 m / total 12.6 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Three-storey sandstone hotel reads as blank two-storey block: symmetrical 1/1 windows, stone lintels, cornice/pediment, porch and EKLUND sign are sparse/absent.

Stage-5 changes: symmetrical 1/1 windows added to rear and both ends at both upper floors; stone lintel/cornice bands and corner quoins; porch posts to ground with railing; stepped pediment with date panel; EKLUND roof sign letter bars both faces; sandstone ashlar. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Roof sign rebuilt at render scale (taller dark panel, thick pale EKLUND letter bars both faces), pediment/date panel enlarged and projected, ground-floor storefront rhythm made explicit with large display glass and stone piers between porch posts. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: none identified. Roof-sign lettering simplified to slabs.

## Judge reviews

None yet — awaiting independent judge.
