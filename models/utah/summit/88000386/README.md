---
nrhp_ref: 88000386
name: Rogers, John H. and Margaretta, House
state: utah
county: summit
city: Park City
address: 455 Park Ave.
gers_id: 4e5bd88f-e543-4dc7-a2ee-0e18803ff7f8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.49692663
lat: 40.64371188
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000386
anchor:
  lon: -111.49692663
  lat: 40.64371188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000df3df669cbdf5bc0aebc3f39655244402618ce35ccdf5bc000f7e1c5675244405b988576cedf5bc0cc457c276652444019a9f754cedf5bc0617b1cbc65524440135c51efcedf5bc0a2b2614d6552444013a4085fcedf5bc0b599547e63524440afb085c5cddf5bc074620fed63524440a97d84abcddf5bc0508c2c9963524440df3df669cbdf5bc0aebc3f3965524440
  bbox:
  - -111.4970053
  - 40.6436613
  - -111.4967904
  - 40.6437919
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Rogers, John H. and Margaretta, House (88000386)

## Evidence
2.5-story stone-and-frame house in three sections: original c.1881 T-cottage frame section (gable roof, drop siding, two double-hung windows in crosswing, door flanked by window in stemwing) raised over above-ground stone basement added 1887 (centre door flanked by pair + single double-hung windows), pyramid-roofed two-story rear section added c.1892 with standing-seam metal roof, gable dormer centred over front door, full-width two-story wrap-around front porch added early 1940s, large brick/stone chimney on north side (Section 7 + photo: stone lower level, frame upper, trees).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 145.6 m2, margin 56.2; three-section house fits trace.
Chosen footprint: GERS 4e5bd88f-e543-4dc7-a2ee-0e18803ff7f8 (Overture 2026-12-16.0, version
2), area 145.6 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49692663, 40.64371188),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.91 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.2 m, total
10.6 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
three-section materials made distinct: above-ground stone basement re-faced in stone-grey with re-cut windows/door, frame upper lightened (wall baseColorFactor), standing-seam metal roof colour separated; roof intersections tied with valley/eave trim bands and pyramid finial; full-width two-storey wrap porch unified under one roof slab with a continuous column row and dense rails both levels. Held status unchanged pending re-judge.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Rogers, John H. and Margaretta, House (88000386)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3, openings 3.5, features 3, materials 2.5, footprint-fit 4 (mean 3.20)
Verdict: HELD
Largest discrepancy: Three-section roof intersections are chaotic and stone basement/frame upper/metal roof materials are not distinct; wrap porch weak.
footprintProblem: none
Regression check: Full-scale mass and regular openings, no floating; porch not clearly open/wrapping in renders.
Justification: Point-in-footprint three-section form and chimney present, but materials/features below bar.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Three-section roof intersections remain chaotic with triangular shards, and stone basement/standing-seam metal roof share a blue-grey palette reading as one material.
footprintProblem: none
Regression check: Vs stage 3: stone basement re-faced with re-cut openings, frame upper lightened, wrap porch unified under one slab with continuous columns/dense rails (verified az 90/270); full-scale mass, regular openings, no floating, but roof shards are geometry.
Justification: Point-in-footprint three-section form, dormer, wrap porch and chimney present and footprint clean, but massing/materials keep the mean below 3.5, so HELD.
