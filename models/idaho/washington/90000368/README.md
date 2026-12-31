---
nrhp_ref: '90000368'
name: Salubria Lodge No. 31
state: idaho
county: washington
city: Cambridge
address: 85 W. Central St.
gers_id: beb2f3fe-e9a9-487e-9c19-902374b9fa0b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.6765948
lat: 44.57308285
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000368
sculpt: sculpt.py
anchor:
  lon: -116.6765948
  lat: 44.57308285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000078c201e34f2b5dc07f918609594946401476f63a4e2b5dc027dc2bf356494640ec8f8bc54a2b5dc083143c855c49464050dc966d4c2b5dc0dcc9969b5e49464078c201e34f2b5dc07f91860959494640
  bbox:
  - -116.6767509
  - 44.572966
  - -116.6764387
  - 44.5731997
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000368 — Salubria Lodge No. 31

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular two-story front-gabled lodge 76x28 ft, lower stucco poured-concrete story with small square windows four each east/west, centered enclosed gabled entrance porch with wide overhanging steep roof/white bargeboards/struts flanked by small square windows, red-brick upper story, string courses uniting ten tall arched double-hung windows around three sides (front two colored glass with Masonic emblem), steep metal-covered roof, wide flat bargeboard/five diagonal brackets, shingled front gable with white brackets/two louvered vents, one rear opening. Photo from southwest.

## Match decision

Chosen candidate 0 score 38.6 (>=34) dist 1.4m area 268.5m2 10.7x25.2m vs documented 8.5x23.2m incl porch, margin 10.2. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.676594800, 44.573082850), never the NRHP point
(-116.67664983499998, 44.57295375900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -42°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.4 m / total 10.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.28, 0.21, 1], roof [0.4, 0.38, 0.36, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Masonic emblems/lettering not modelled; lower stucco story represented by band (single wall material). Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.20, footprint fit 3, footprintProblem too-big (merged recorded as too-big where applicable; cap stands, quality improved only). Lower stucco storey in distinct trim material under red-brick upper, shingled front gable with vents/bargeboard/brackets, string course at material break, stucco porch, rear opening. Footprint cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/4/3/2.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Arched upper windows and small square lower windows read well, but the lower stucco storey renders red brick like the upper, and shingled front gable brackets/vents are weak; 10.7x25.2 m footprint exceeds the documented 76x28 ft lodge, capping fit.
footprintProblem: too-big

Final scores: 3.5/4/3.5/4/3 = 3.60
Verdict: HELD
Largest discrepancy: Stucco lower storey, brick upper, arched windows and gable vents now read, but the footprint exceeds the documented 76x28 ft lodge, capping the verdict.
footprintProblem: too-big
