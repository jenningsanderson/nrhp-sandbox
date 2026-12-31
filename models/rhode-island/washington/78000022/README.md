---
nrhp_ref: '78000022'
name: Six Principle Baptist Church
state: rhode-island
county: Washington
city: North Kingstown
address: 85 Old Baptist Rd.
gers_id: 4b50dcbe-5748-4e19-81e4-a45e8f31898f
overture_version: 4
status: finished
lon: -71.49091154999999
lat: 41.593013825
eave_height_m: 3.4
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000022
sculpt: sculpt.py
anchor:
  lon: -71.49091154999999
  lat: 41.593013825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000bb3d0ce69df51c0e2da9abee8cb444081f4030d6cdf51c0fa02c46ee9cb44403a8abd616cdf51c0bf380202e7cb4440c4488a236adf51c03dd0af52e6cb44400bb3d0ce69df51c0e2da9abee8cb4440
  bbox:
  - -71.4909901
  - 41.5929664
  - -71.490833
  - 41.5930613
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: bcb80fba-9075-420f-9860-e376799e1258
  judge_agent: 15d7447e-98d9-4940-a156-b246223490c4
  fix_agent: de007d5f-1b9b-4661-9c0f-bacd8758fd2f
  rejudge_agent: 86e4b71c-a9f6-41a2-9eb0-bd3a3fd17737
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000022 — Six Principle Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000022.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Small one-room meetinghouse only 26x38 ft, rebuilt Greek Revival 1842 over c.1703-10 core; one-storey gable-roofed clapboarded timber building, central front entrance on east gable end (photo 1 facade from south-southeast).
- Windows two on each long side, 12/12 sash set high with fascia across their tops; two smaller shorter windows high at west end. Plain panelled corner pilasters, flat fascia under eaves, plain enframements.
- Doorway flat unfluted Doric pilasters, frieze + simple flat cornice, two tall vertical door panels. Recent cement basement and very shallow gabled west extension (lavatory/stair), narrower and lower, original rear clapboarding/high windows visible inside it.

## Match decision

Chosen candidate 0 (4b50dcbe) score 38.8 dist 1.2m area 96.0m2: rotated rectangle 11.6x8.4m = documented 38x26ft (11.6x7.9m) plus west extension. Rejected Stony Lane Baptist Church 75m south (517.8m2, different modern church) despite name similarity.
Chosen GERS 4b50dcbe-5748-4e19-81e4-a45e8f31898f (Overture 2026-12-16.0 version 4, area 96.0m2).
Anchor = footprint ring vertex-mean (-71.49091154999999, 41.593013825), never the NRHP point [-71.49095942299994, 41.592971599000066].

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.6m /
   total 6.2m from documented storeys/form and photos
   (Overture height: 2.9525976181030273).
Gaps/inference: West extension modelled within footprint west metre; box pews/interior not modelled. Unseen elevations follow the documented
rhythm; fine ornament is bands/blocks; lettering/signage is plain bands,
not modelled text.

Stage-5 (judge fixes): invented east-gable window removed; centred gable-end door with Doric pilasters, frieze and flat cornice; two equal high side windows per long side with fascia across tops; two smaller high west windows; roof pitch lowered; white clapboard; shallow narrower west extension distinct and lower. Panelized; explicit colours.

## Judge reviews

# JUDGE — 78000022 Six Principle Baptist Church

Final scores: 3/2/3/3/4.5 = 3.1
Verdict: HELD
Largest discrepancy: An invented high window sits in the east gable front, while the documented two high windows on each long side are reduced to one tall window and a slit.
footprintProblem: none

Scores are massing/openings/features/materials/footprint, judged independently against nomination Section 7 text and photos in cache-washington-4 and the sculptor render (render-78000022.png); no render.png was in the building dir. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3: one-storey gable-roofed meetinghouse box is right in plan, but the roof is far too steep/tall versus photo 1 and the shallow west extension barely reads.
- Openings 2: Section 7 gives a central east-gable entrance, two 12/12 windows high on each long side with fascia across their tops, and two smaller high west windows; render adds a gable window that does not exist and loses the side pair.
- Features 3: corner pilasters, eaves fascia and door surround are token-present; Doric pilasters/frieze/cornice of the doorway are not legible.
- Materials 3: beige walls/dark roof versus white clapboard in photos 1/3; cement basement band is over-dark.
- Footprint 4.5: 11.6x8.4 m rectangle matches documented 26x38 ft plus west extension; the modern Stony Lane church to the south was correctly rejected, identity not provisional.

## Regression / detail pass

Silhouette-detail error: plain gable front given a window (invented detail) while the regular side-window pair is made irregular. Roof pitch exaggeration distorts an otherwise simple form.

## Concrete fixes

1. Remove the east gable window; centre the door on the gable end with Doric pilasters, frieze and flat cornice.
2. Restore two equal high 12/12 windows per long side with fascia across their tops, plus two smaller high west windows.
3. Lower roof pitch/eave-to-ridge height toward photo 1 and whiten the clapboard.
4. Model the shallow narrower west extension as a distinct lower gabled volume.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3.5/4.5 = 3.7
Verdict: PASS
Largest discrepancy: The two high side windows render as narrow slits and the shallow west extension barely reads.
footprintProblem: none
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: one-storey gable meetinghouse with lowered roof pitch closer to photo 1 and a distinct lower west extension, though the extension is barely legible in this view; no stage-3 regression. Openings 3.5: invented east-gable window removed, door centred on the gable end, and two equal high windows per long side restored per Section 7, albeit narrow in render. Features 3.5: corner pilasters, eaves fascia and door pilasters/frieze/flat cornice are present as plain bands. Materials 3.5: white clapboard with plainer cement basement matches photos 1/3. Footprint 4.5: 11.6x8.4 m rectangle matches documented 26x38 ft plus west extension, modern Stony Lane church correctly rejected, identity not provisional. Pass bar met. Candidate.gltf hash-matches rounds/stage-5.gltf (verified sha256).
