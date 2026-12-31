---
nrhp_ref: '89002263'
name: Jewell Building
state: idaho
county: washington
city: Cambridge
address: 15 N. Superior
gers_id: eff5b9f7-b728-4c17-a59b-1aeba0d1c8ef
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.676789175
lat: 44.571991425
eave_height_m: 5.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002263
sculpt: sculpt.py
anchor:
  lon: -116.676789175
  lat: 44.571991425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000030f65e7c512b5dc0a088450c3b494640a0bf756a532b5dc02545bf1138494640a2ce818a4f2b5dc03f0ffffa32494640fc64d69c4d2b5dc050125cf63549464030f65e7c512b5dc0a088450c3b494640
  bbox:
  - -116.6769663
  - 44.5718683
  - -116.6766121
  - 44.5721145
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002263 — Jewell Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story timber commercial building 82x40 ft facing southeast, tall stepped false front two units (taller 26 ft, shorter 17 ft) with decorative brackets under protruding cornice, vertical paneling, transom windows, double door flanked by 80x84in picture windows plus another picture window/single door with transoms, 8/12 front gable roof and 5/12 wing roof corrugated metal painted, shiplap siding, no NE openings, sliding door SW, rear service entrances. Photo front with MUSEUM sign (lettering not modelled).

## Match decision

Chosen candidate 0 score 36.9 (>=34) dist 3.1m area 348.8m2 name 'Cambridge Museum' 14.0x25.6m vs documented 12.2x25.0m, margin 15.2. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.676789175, 44.571991425), never the NRHP point
(-116.67678184799996, 44.57186481900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 48°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 5.2 m / total 7.9 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.76, 0.7, 0.58, 1], roof [0.42, 0.4, 0.38, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture wood.
Gaps: Stepped false front as two parapet boxes; sign lettering not modelled. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.90, footprint fit 3.5, footprintProblem none (merged recorded as too-big where applicable; cap stands, quality improved only). Degenerate zero-depth false fronts replaced by real-depth stepped fronts (26 ft / 17 ft), roofs lowered behind them, enlarged picture windows with transoms, vertical paneling, bracketed cornices, SW sliding door, NE side left blank per nomination. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 2.5/3/2/3.5/3.5 = 2.90
Verdict: HELD
Largest discrepancy: Tall stepped false front (26 ft/17 ft units) is lost under two huge steep gable roofs; picture windows/transoms shrink to small square openings and bracketed cornice/vertical paneling do not read.
footprintProblem: none

Final scores: 3/3.5/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Picture windows, transoms and vertical paneling improved, but two huge steep gable roofs still dominate the stepped false front.
footprintProblem: none
