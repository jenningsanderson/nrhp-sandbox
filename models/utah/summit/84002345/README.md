---
nrhp_ref: 84002345
name: Raddon, LaPage H., House
state: utah
county: summit
city: Park City
address: 817 Woodside Ave.
gers_id: 87cba1fd-5e04-41e6-8a58-f906e97fc8f6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49971455
lat: 40.64708923
eave_height_m: 3.6
total_height_m: 6.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002345
anchor:
  lon: -111.49971455
  lat: 40.64708923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006730a1ddfcdf5bc0a01b9ab2d3524440327c9f05fcdf5bc0355772bad1524440869ad7c7f9df5bc03a3c84f1d3524440bb4ed99ffadf5bc01041d5e8d55244406730a1ddfcdf5bc0a01b9ab2d3524440
  bbox:
  - -111.4998087
  - 40.6470254
  - -111.4996204
  - 40.647153
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Raddon, LaPage H., House (84002345)

## Evidence
1-story frame bungalow c.1916, clipped-gable (gambrel) low-pitch roof, long rectangular form gable end to street, drop siding, symmetrical facade door centred between two horizontal 3-part window bays with shutters, small entrance hood on piers, roof extended on south side as covered walkway with arched openings (Section 7 + photo: dark siding, white trim, chimney).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 39.1, 0.9 m, margin only 4.8 over candidate 1; 109.2 m2 fits long bungalow + side walkway.
Chosen footprint: GERS 87cba1fd-5e04-41e6-8a58-f906e97fc8f6 (Overture 2026-12-16.0, version
2), area 109.2 m2, candidate score 39.1, distance 0.9 m.
Anchor is the footprint ring vertex-mean (-111.49971455, 40.64708923),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.93 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.6 m, total
6.45 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
clipped-gable/gambrel end profiles given full-scale trim barge fascias following both roof pitches at both ends; arched side walkway re-faced with siding piers between smaller individual arched openings (no longer over-glazed); shutters beside the facade 3-part bays and seated piers under the entrance hood. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Raddon, LaPage H., House (84002345)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3, openings 3, features 3.5, materials 4, footprint-fit 2.5 (mean 3.20)
Verdict: HELD
Largest discrepancy: Roof reads as a plain long gable rather than the documented clipped-gable/gambrel ends, and the arched side walkway is over-glazed.
footprintProblem: unsure-match
Regression check: Open walkway/hood at full scale, no floating parts; window rhythm regular (X-diagonals are painter triangulation, not geometry).
Justification: Long bungalow, dark siding/white trim, chimney and arched walkway match photo/Section 7; identity remains provisional (margin 4.8), cache does not prove it. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Clipped-gable/gambrel end profile still reads mostly as a plain long gable; arched walkway openings remain large and dark.
footprintProblem: unsure-match
Regression check: Vs stage 3: walkway now individual arched openings between siding piers and hood piers seated; no regression, porch/walkway open and full scale, X-diagonals are painter triangulation.
Justification: Long bungalow, dark siding/white trim, chimney, shutters and arched side walkway match Section 7/photo. Identity-held (margin 4.8); cache does not prove identity, so HELD regardless of scores.
