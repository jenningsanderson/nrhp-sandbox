---
nrhp_ref: '11000757'
name: Morgan Union Pacific Depot
state: utah
county: morgan
city: Morgan
address: 98 N. Commercial St.
gers_id: e6ad3b80-1c44-4821-8b4f-1aa3ea867e69
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.671196525
lat: 41.046213800000004
eave_height_m: 3.8
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000757
anchor:
  lon: -111.671196525
  lat: 41.046213800000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000001a19a37f3ea5bc06cf2ef8ee7854440dd297865f2ea5bc035d3bd4eea85444005f63d8ff6ea5bc063efc517ed854440764fc35cf7ea5bc06a8a5b60ea85444001a19a37f3ea5bc06cf2ef8ee7854440
  bbox:
  - -111.6713478
  - 41.0461291
  - -111.6710447
  - 41.046298
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000757 — Morgan Union Pacific Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Morgan Union Pacific Depot (1926), Spanish Colonial Revival, single-story narrow rectangular stucco building, side-gabled red bar-tile roof, projecting bays on track (NE) and street (SW) sides, bracketed shed roof over track-side entrance and duplicate over street waiting-room window, UP shield over street bay, herringbone red-brick panels under windows, soldier-brick course, SE double doors to raised loading dock, attic door in gable, 'Morgan' letters on gable ends (lettering not modelled), NW double-hung windows. Text Section 7 read; Photos PDF not digitized, photos in Text PDF.

## Match decision

REASSIGNED with identity held: nearest 22a0f4f7 (43.9 m, 13.2x8.3 m) rejected - too short/square for the narrow depot and on the commercial frontage; chosen e6ad3b80 (73.7 m from NRHP point, 236 m2, 23.3x10.2 m long axis NW-SE parallel to tracks/Commercial St) is the only long narrow rail-aligned footprint in the NE cluster, convergent with waiting-room/office/baggage linear plan (platform likely in trace). NRHP point appears offset SW to the street. Anchor unverified.
Anchor = footprint ring vertex-mean (-111.671196525, 41.046213800000004),
never the NRHP point [-111.67134981099997, 41.04551130900006]. Footprint 235.6 m2,
dist 73.7 m, score 0.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 5.9 m. Eave 3.8 m / total 5.9 m from nomination description + photo proportion; Overture height 3.8338534832000732 not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

Side-gable red bar-tile roof rebuilt as clean panelized medium-pitched planes with shallow eaves (broken notch gone); track bay projects more than street bay per text; bracketed shed roofs lowered below the main eave over track entrance and street waiting-room window; herringbone red-brick panels (incl. street bay) and soldier course in roof-red; UP shield disc over street bay window; SE double doors to raised dock and attic gable doors both ends; regular multi-pane windows. Reassigned-GERS identity (73.7 m from NRHP point) NOT re-verified in this round - unsure-match flag stands.

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — Morgan Union Pacific Depot (11000757)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Long narrow stucco/red-tile massing is present but the roof has a broken notch/hole, projecting track/street bays and bracketed shed roofs barely read, herringbone brick panels/shield are absent, and the footprint is a reassigned trace 73.7 m from the NRHP point.
footprintProblem: unsure-match

## Fix instructions

Verify the reassigned GERS identity against address/track alignment before further detail; repair the side-gable red bar-tile roof into clean medium-pitched planes with shallow eaves; project both bays (track side more), add bracketed shed roofs over track entrance and street waiting-room window, herringbone red-brick panels and soldier course, SE double doors to raised dock, attic gable door and regular multi-pane windows; keep stucco pale but add red brick contrast.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Clean red-tile side gable and stucco read, but projecting track/street bays, bracketed shed roofs, UP shield and herringbone panels are barely legible in render, and the reassigned footprint 73.7 m from NRHP point remains unverified.
footprintProblem: unsure-match
Regression check: Roof notch repaired vs stage-3 with no silhouette regression; identity/footprint problem unchanged, window shards remain.
