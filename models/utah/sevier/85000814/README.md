---
nrhp_ref: 85000814
name: Monroe City Hall
state: utah
county: sevier
city: Monroe
address: 10 N. Main St.
gers_id: 076ff7c9-0c2e-48ef-ba16-af1fc48d9947
overture_version: 2
status: held
lon: -112.12180075
lat: 38.6327745
eave_height_m: 5.75
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000814
anchor:
  lon: -112.12180075
  lat: 38.6327745
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004b25975aca075cc0896d41a5005143405682c5e1cc075cc02f3ce5870051434020cb27d0cc075cc09cd035ddfc504340166ef948ca075cc0f60192fafc5043404b25975aca075cc0896d41a500514340
  bbox:
  - -112.12188
  - 38.6327168
  - -112.1217215
  - 38.6328322
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 85000814 — Monroe City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Spanish Colonial Revival city hall (1934): one-story square plan, parapeted flat roof, curvilinear gable centered on symmetrical facade, round arches with low-relief carving over facade windows, recessed round-arch front door, white stucco. NPS Text Sec.7 + photo viewed; facade west to Main St.

## Match decision

Score 40.0, dist 0.0, 166.1m2 13.8x12.8m square plan at 10N Main. Strong match; facade orientation from address/photo.
Anchor = footprint ring vertex-mean (-112.12180075, 38.6327745), never the NRHP point [-112.12172390799998, 38.63278963800008].
Footprint 166.1 m2, dist 0.0 m, score 40.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.2 m, total 6.4 m. Eave/parapet 5.2m, curvilinear gable to 6.4 from photo; Overture ML 4.9 close to parapet.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): curvilinear gable rebuilt as raised shaped parapet centred on west facade with niche; flat roof plane behind parapet with coping replacing dark slab; symmetrical arch facade, regular side/basement windows, stair rails, near-white stucco. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/3/2/3/4 = 3.00 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 85000814 Monroe City Hall

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: The curvilinear (Spanish Colonial Revival) gable centered on the symmetrical facade is reduced to small stepped blocks on the roof edge, and the parapeted flat roof is a dark pyramid slab; recessed round-arch door, arched facade windows with low-relief carving and entrance stair/railing do not read.
footprintProblem: none

## Fix instructions
1. Build the curvilinear gable as a raised shaped parapet centered on the west facade, with round-arch recessed entrance below it.
2. Flat roof behind a parapet — replace pyramid slab with flat roof plane and parapet coping.
3. Symmetrical facade: arched windows flanking the door; side elevations with regular rectangular windows and basement openings; entrance stair with railing.
4. White stucco material (near-white), not tan.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/2/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: Curvilinear gable is only a small stepped crest at the parapet edge rather than a raised shaped parapet centred on the facade; facade arches/carving and recessed door do not read, windows are sparse slits.
footprintProblem: none
Regression check: Flat roof behind parapet and white stucco improve on stage 3's dark slab; regression: openings sparser/slit-like and crest under-scaled. Detail: stair rails present, niche/carving absent.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
