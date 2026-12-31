---
nrhp_ref: '84001114'
name: Brown's Creek CCC Camp Barracks
state: idaho
county: clearwater
city: Weippe
address: 105 1st St. E.
gers_id: 8d17090f-1644-4d27-846c-f0ab189269db
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.9372571
lat: 46.37601635
eave_height_m: 3.1
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001114
sculpt: sculpt.py
anchor:
  lon: -115.9372571
  lat: 46.37601635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c8b7770dfafb5cc0a1f2542c2330474025dfb600fefb5cc06536c824233047400781f0fcfdfb5cc04310316f1f304740aa59b109fafb5cc07fccbd761f304740c8b7770dfafb5cc0a1f2542c23304740
  bbox:
  - -115.9373781
  - 46.3759593
  - -115.9371361
  - 46.3760734
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001114 — Brown's Creek CCC Camp Barracks

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive nearest, merged/oversize footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1930s CCC barracks, one-story frame, green asbestos-shingle siding over tongue-and-groove, shingled gable roof, concrete foundation, plain milled trim/exposed rafters/bargeboards, eight bays along ~50ft side walls with six-pane bottom-hinged windows, each ~20ft end wall centered door with gabled stoop, wooden steps/railings and small ventilator above door; moved Musselshell then Weippe 1982 as library. Photos: south gable end (door, flanking windows, ventilator, adjacent dark building left) and long side (seven windows visible, gable roof) viewed.

## Match decision

Chosen nearest 8d17090f 231.7m2 18.5x12.5m true dist 12.6m NW, assumptive <=25m flagged - footprint is about double barracks 50x20ft area, interpreted as barracks merged with adjacent library building visible in south photo; historic barracks modelled as east portion with end doors N/S, annex lower west. REJECTED 728767de 92.5m2 26.5m east across street (area matches but 9.1x13.5m proportions/location do not) - judge to verify identity. True distances recomputed; original score/distM not trusted.
Chosen GERS `8d17090f-1644-4d27-846c-f0ab189269db` v4, true dist 12.6 m, area 231.7 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-115.9372571, 46.37601635), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.6×12.6 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 3.1 m / total 5.4 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.55, 0.62, 0.52, 1], roof [0.42, 0.4, 0.37, 1], accent [0.9, 0.89, 0.84, 1], texture shingle.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): barracks at documented 50x20 ft with eight regular bays per long side, end doors/gabled stoops/ventilators, annex demoted south in merged footprint. Identity re-verified vs rejected 92.5 m2 candidate: its area matches 50x20 ft (92.9 m2) but 9.1x13.5 m proportions and across-street location (26.5 m) do not fit, so merged chosen outline kept; identity cap remains honest. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): annex demoted plain (not white) under one thin shed plane; deeper green shingle wall; six-pane sash as plain 1x2 grid, no X; stoop/main eaves thinned. Merged-footprint cap (2) remains. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 84001114 Brown's Creek CCC Camp Barracks (clearwater, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Footprint is about double the 50x20 ft barracks (231.7 m2, 12.6 m assumptive) and annex dominates; eight-bay side rhythm is not achieved
footprintProblem: merged-footprint

Photo: one-story green-shingled barracks, gable roof, centered end doors with stoops, long side window row. Model has end door/steps and side windows but merged annex mass and bay count are wrong. Fix: verify identity vs rejected 92.5 m2 candidate, true-scale barracks.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 50x20 ft barracks with regular side bays, end doors/stoops/ventilators improved vs stage-3, but annex is a white open/fragmented-roof block, six-pane windows carry X mullions and green shingle reads pale
footprintProblem: merged-footprint — 231.7 m2 outline about double the barracks, interpreted as merged with adjacent building; rejected 92.5 m2 candidate not excluded by parcel evidence, capped at 2

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 50x20 ft barracks with regular side bays, end doors/gabled stoops/ventilators and plain single-plane annex shed improved with no regression, but side windows are tall vs small six-pane photo sash and green shingle palette remains pale
footprintProblem: merged-footprint — 231.7 m2 outline about double the barracks, interpreted as merged with adjacent building; rejected 92.5 m2 candidate not excluded by parcel evidence, capped at 2
