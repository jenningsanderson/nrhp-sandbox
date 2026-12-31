---
nrhp_ref: '02001344'
name: First Congregational Church and Meetinghouse
state: vermont
county: Windham
city: Townshend
address: Near jct. of VT 30 and VT 35
gers_id: c48b3425-a728-4896-871c-391a8e53d057
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Stage-5 fix verified:
  nave cut to documented 60x40ft, lower 1971 rear wing separated, tall two-tier steeple with octagonal
  belfry/needle spire, pedimented front with 4 pilasters/twin doors/modillions and regular 6-bay arched
  sides. Still held: spire reads as a squat dark cone rather than the photo''s slender needle, front pilasters/doors
  are barely legible in render, and rear wing is a plain long mass.'
lon: -72.66894846666666
lat: 43.047033150000004
eave_height_m: 7.0
total_height_m: 20.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001344
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Stage-5 fix verified:
    nave cut to documented 60x40ft, lower 1971 rear wing separated, tall two-tier steeple with octagonal
    belfry/needle spire, pedimented front with 4 pilasters/twin doors/modillions and regular 6-bay arched
    sides. Still held: spire reads as a squat dark cone rather than the photo''s slender needle, front
    pilasters/doors are barely legible in render, and rear wing is a plain long mass.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
footprint_problem: none; named footprint
sculpt: sculpt.py
anchor:
  lon: -72.66894846666666
  lat: 43.047033150000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003295d97bcc2a52c0c62a4aae07864540353a3135d32a52c0b591466007864540cae2fe23d32a52c069a44a3904864540542e9e8bd02a52c057957d570486454036d0d787d02a52c0812ed0a403864540a9dfe066cc2a52c01017cad3038645403295d97bcc2a52c0c62a4aae07864540
  bbox:
  - -72.6691411
  - 43.0469862
  - -72.6687257
  - 43.0471094
publishable: false
---

# 02001344 — First Congregational Church and Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1790/c.1840 Federal-Gothic/Greek Revival church-meetinghouse, 60x40ft 2.5-story wood frame clapboard, slate front-gable roof, 3x6 bays, pedimented east front with 4 pilasters, interior front tower, modillion cornices, twin front doors.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c48b3425 score 58.0, dist 1.0m, area 406m2, named 'First Congregational Church'; evidence ['dist 1.0m', "name-sim 0.76 'First Congregational Church'"]. Rejected neighbours: 91cd4269 (16, 24m), ad299fc9 (15, 25m). Anchor = footprint ring vertex-mean (-72.66894846666666, 43.047033150000004), never
the NRHP point ([-72.66893042999999, 43.047113600000046]). Identity: confident.
Footprint problem: none; named footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 2°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 6 side bays, window bands [(1.0, 3.2), (4.4, 6.4)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 7.0 m, roof ridge 10.8 m, overall 15.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.7, HELD): Model is a 33.4x13.1m rectangle (documented 60x40ft/18.3x12.2m) so the nave is nearly twice too long; tall multi-stage belfry and needle spire in photo 1 collapse to a squat tower with pyramid cap, pedimented front/4 pilasters/twin doors/modillions absent, side arched windows sparse and clustered at the east end.

Fix applied: Nave cut to documented 60x40ft at the east/front end with the 1971 rear wing as a separate lower west mass; tall two-tier steeple (square base, octagonal belfry, steep octagonal spire + finial) replaces squat pyramid tower; pedimented east front with 4 full-height pilasters, twin front doors, modillion brackets and regular 6-bay side arched windows.
