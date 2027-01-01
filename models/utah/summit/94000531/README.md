---
nrhp_ref: 94000531
name: Bardsley, Dr. William, House
state: utah
county: summit
city: Park City
address: 517 Park Ave.
gers_id: c35dbfb0-123f-43cc-9659-afeac53573f4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.49713157
lat: 40.64416252
eave_height_m: 6.6
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000531.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000531.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000531
anchor:
  lon: -111.49713157
  lat: 40.64416252
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000090076c18cfdf5bc0487e0e3d735244401e1bdc31d0df5bc07061dd7877524440e124cd1fd3df5bc0650113b87552444000411427d2df5bc0071feffa71524440ee4e88cad0df5bc036b7f8ca72524440421fd1a9d0df5bc00176244d7252444090076c18cfdf5bc0487e0e3d73524440
  bbox:
  - -111.497261
  - 40.6441034
  - -111.4970151
  - 40.644271
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Bardsley, Dr. William, House (94000531)

## Evidence
Frame cross-wing house, perpendicular cross-wing with gable end to street a full two stories, Italianate box bay window on front of cross-wing with paired double-hung windows above and decorative bargeboard in gable, southern wing originally one story with attic expanded (1993 rehab re-created historic gable form, slightly higher ridge), restored porch with columns/balustrade extended south, drop siding, garage beneath north cross-wing, stone retaining wall at front (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by name convergence: named 'Dr. William Bardsley House', score 42.0, 14.0 m, 235.7 m2 fits cross-wing house + garage; nearer unnamed candidates 1-2 (98-105 m2) rejected as neighbouring houses, name+size assign candidate 0.
Chosen footprint: GERS c35dbfb0-123f-43cc-9659-afeac53573f4 (Overture 2026-12-16.0, version
2), area 235.7 m2, candidate score 42.0, distance 14.0 m.
Anchor is the footprint ring vertex-mean (-111.49713157, 40.64416252),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.6 m, total
10.15 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Italianate box bay rebuilt full scale on the cross-wing front (deeper/wider, hip cap, paired windows, trim band, brackets) with enlarged paired windows above and stepped decorative bargeboard up both gable slopes; restored porch extended around the south side with denser rail and steps; garage beneath the cross-wing re-cut on the side elevation with a stone retaining wall. Oversize trace: documented house modelled within it, held status unchanged.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Bardsley, Dr. William, House (94000531)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3, openings 3, features 2.5, materials 3.5, footprint-fit 2.5 (mean 2.90)
Verdict: HELD
Largest discrepancy: Italianate box bay with paired windows above, restored porch and garage beneath cross-wing are not legible; cross-wing gable largely blank.
footprintProblem: too-big
Regression check: Cross-wing silhouette full scale and grounded, side rhythm regular, no floating; porch openness not demonstrated.
Justification: Name-matched cross-wing house present, but signature bay/porch/garage and oversize trace are below bar.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Italianate box bay with paired windows above, restored porch and garage beneath the cross-wing are still not clearly legible; cross-wing gable remains largely blank in render.
footprintProblem: too-big
Regression check: Vs stage 3: bay deeper/wider with hip cap/brackets, stepped bargeboard, porch extended south and garage/retaining wall re-cut; cross-wing silhouette grounded, side rhythm regular, porch openness only partly demonstrated.
Justification: Name-matched cross-wing house present, but signature bay/porch/garage legibility and oversize 235.7 m2 trace are below the bar, so HELD.
