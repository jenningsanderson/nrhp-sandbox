---
nrhp_ref: 84002421
name: Willis, Joseph S., House
state: utah
county: summit
city: Park City
address: 1062 Park Ave.
gers_id: eb1a8048-164c-402e-ac8f-a776bf4bc3e4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.5007634
lat: 40.65009435
eave_height_m: 3.7
total_height_m: 6.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002421
anchor:
  lon: -111.5007634
  lat: 40.65009435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e19ba6cf0ee05bc07f68e6c935534440cfd72c970de05bc063b7cf2a33534440726836340ae05bc0fc276ecb36534440832cb06c0be05bc018d9846a39534440e19ba6cf0ee05bc07f68e6c935534440
  bbox:
  - -111.500904
  - 40.649999
  - -111.5006228
  - 40.6501897
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Willis, Joseph S., House (84002421)

## Evidence
1-story frame Craftsman bungalow c.1922, low-pitch broad gable roof with overhang, exposed rafters and brackets, full-width front porch under roof extension enclosed by low drop-siding wall instead of balustrade, drop siding, small shed-roof extension at right angles at rear of south side (Section 7 + photo: light siding, side extension).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, margin 53.6; 231.4 m2 trace oversize/merged with rear extension and yard structures, documented bungalow modelled within it, trace not filled.
Chosen footprint: GERS eb1a8048-164c-402e-ac8f-a776bf4bc3e4 (Overture 2026-12-16.0, version
1), area 231.4 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.50076340, 40.65009435),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.7 m, total
6.75 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
full-width porch enclosed by the documented low drop-siding wall with trim cap (replacing the balustrade reading); exposed rafter tails/brackets added under the broad eaves on front and both sides, with an overhang band. Oversize/merged 231.4 m2 trace cannot be shrunk — documented bungalow modelled within it, held status unchanged.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Willis, Joseph S., House (84002421)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3, materials 3.5, footprint-fit 2 (mean 3.10)
Verdict: HELD
Largest discrepancy: 231.4 m2 oversize/merged trace not filled by documented bungalow; enclosed low porch wall/exposed rafters weak.
footprintProblem: too-big
Regression check: Low broad gable full scale, porch grounded/open in part, side window rhythm regular, no floating.
Justification: Craftsman bungalow form and side extension match, but footprint fit below bar.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: 231.4 m2 oversize/merged trace is not filled by the documented bungalow; model bbox is far broader than the house form.
footprintProblem: too-big
Regression check: Vs stage 3: low drop-siding porch wall with trim cap replaces balustrade reading and rafter tails/brackets/overhang band added; low broad gable full scale, side rhythm regular, no floating.
Justification: Craftsman bungalow form and side extension match, but footprint-fit is below the PASS bar, so HELD.
