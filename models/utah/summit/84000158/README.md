---
nrhp_ref: 84000158
name: Rowe, Nicholas, House
state: utah
county: summit
city: Park City
address: 150 Main St.
gers_id: 5cdd757d-3d16-40c3-9370-3f53a24fc8dd
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.4940724
lat: 40.640441
eave_height_m: 7.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000158
anchor:
  lon: -111.4940724
  lat: 40.640441
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007427d87f9ddf5bc032c45675fb514440e4a837fe9fdf5bc002caf0e9fb51444025c6d743a0df5bc04b40a77bf8514440b54478c59ddf5bc07b3a0d07f85144407427d87f9ddf5bc032c45675fb514440
  bbox:
  - -111.4941568
  - 40.6403817
  - -111.493988
  - 40.6405003
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Rowe, Nicholas, House (84000158)

## Evidence
Hall-and-parlor converted to 2-story frame commercial: flat roof, squared 2nd story projecting beyond 1st over an open porch on square piers, symmetrical facade (door between 2 windows below, two window pairs above), original gable visible on north side, rear extension (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint.
Chosen footprint: GERS 5cdd757d-3d16-40c3-9370-3f53a24fc8dd (Overture 2026-12-16.0, version
3), area 150.9 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49407240, 40.64044100),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.2 m, total
7.8 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
flat roof made explicit with parapet coping; squared second story now projects over the open porch on square piers with two window pairs above.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Rowe, Nicholas, House (84000158). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Roof is a sloped hip-like mass, not flat; squared second story projecting over open porch reads only weakly and facade window pairs are illegible.
footprintProblem: none
Regression check: Open porch on square piers present; side windows regular; dark siding matches photo; flat-roof regression noted.
Justification: Hall-and-parlor commercial conversion, dark frame walls and porch match, but flat roof/projection signature is softened below bar.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.36, 0.26, 0.19), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Massing is boxy/long and original north gable is not legible in either azimuth.
footprintProblem: none
Regression check: Stage 5 vs 3: flat roof/parapet coping explicit, squared second story projects over open porch on square piers, window pairs regular; no regression.
Justification: Dark frame commercial conversion, flat roof, projecting upper story and symmetrical pairs match photo/Section 7.
