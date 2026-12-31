---
nrhp_ref: '80000344'
name: Estey Organ Company Factory
state: vermont
county: Windham
city: Brattleboro
address: Birge St.
gers_id: be7bf0d7-ef80-477b-9867-74a7f03e40d8
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified
  in 4-azimuth render: bay swap corrected (4 across street gable, 10 arched along 30.5 m side), canopied
  entrance, tin corner boards/cornice, separate lower interior-yard block. Still held: only 2 of 11 principal
  buildings modelled, side windows dark-on-dark slate barely legible on half the long elevation, interior
  block is an inferred split of the single footprint.'
lon: -72.5671305
lat: 42.8472723
eave_height_m: 10.8
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000344
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified
    in 4-azimuth render: bay swap corrected (4 across street gable, 10 arched along 30.5 m side), canopied
    entrance, tin corner boards/cornice, separate lower interior-yard block. Still held: only 2 of 11
    principal buildings modelled, side windows dark-on-dark slate barely legible on half the long elevation,
    interior block is an inferred split of the single footprint.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.5
footprint_problem: 'complex footprint: modelled front-row factory block mass only; other 14 contributing
  buildings separate footprints, not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.5671305
  lat: 42.8472723
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000755f29264a2452c081a9b0636d6c454023ddcf29482452c091f4c4ce6f6c4540c0a849954d2452c003a5b272796c4540132ba3914f2452c0f3599e07776c4540755f29264a2452c081a9b0636d6c4540
  bbox:
  - -72.5673565
  - 42.8470883
  - -72.5669045
  - 42.8474563
publishable: false
---

# 80000344 — Estey Organ Company Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Estey Organ Factory complex: 11 principal buildings; Birge St front row 3.5-story wood-frame slate-shingle walls/roofs, c.30x100ft 4x10 bays gable roofs perpendicular to street, tin corner boards/cornices, canopied entrances.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen be7bf0d7 score 35.3, dist 4.7m, area 546m2; evidence ['dist 4.7m']. Rejected neighbours: a92b29b9 (31, 9m), cf9d8102 (27, 13m). Anchor = footprint ring vertex-mean (-72.5671305, 42.8472723), never
the NRHP point ([-72.56726916599996, 42.84749081700005]). Identity: matched (score>=34).
Footprint problem: complex footprint: modelled front-row factory block mass only; other 14 contributing buildings separate footprints, not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 130°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   4 front bays, 10 side bays, window bands [(1.2, 3.8), (5.0, 7.6), (8.8, 10.4)].
3. Materials/refinement: ashlar texture, wall [0.32, 0.34, 0.38], roof [0.28, 0.3, 0.34];
   eave 10.8 m, roof ridge 14.6 m, overall 14.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.2, HELD): Only one 42.4x13.0 m block for an 11-building complex (front-row units documented c.30x100 ft, 4x10 bays); bay counts are swapped in the build, cramming 10 arched windows across the 13 m end and only 4 along each 42 m side, with no canopied entrances, tin corner boards/cornices or separate front-row/interior-yard buildings.

Fix applied: Bay swap corrected: 4 bays across the 13 m street gable end, 10 arched bays along each 30.5 m side of the 30x100 ft front-row unit (slate-shingle walls, tin corner boards/cornice, canopied center-right entrance); a separate lower interior-yard block stands west across a court gap instead of one undifferentiated 42 m block. Other contributing buildings remain separate footprints, not modelled.
