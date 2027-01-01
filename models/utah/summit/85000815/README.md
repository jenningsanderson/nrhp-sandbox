---
nrhp_ref: 85000815
name: Marsac Elementary School
state: utah
county: summit
city: Park City
address: 431 Marsac
gers_id: 7822cfae-0ac4-42f3-a87d-164fbf0b64d9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.4948151
lat: 40.6443907
eave_height_m: 11.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000815.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000815.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000815
anchor:
  lon: -111.4948151
  lat: 40.6443907
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b4893842abdf5bc00cbc49c274524440ecc20fcea7df5bc0ab6521f076524440de7eafd7aadf5bc017ddd50682524440a745d84baedf5bc0a1b2abda7f524440b4893842abdf5bc00cbc49c274524440
  bbox:
  - -111.4950132
  - 40.6441882
  - -111.494617
  - 40.6445931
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
# Marsac Elementary School (85000815)

## Evidence
Three-story PWA Moderne elementary school 1935-36, rock-faced yellow brick, flat roof with low terracotta coping band, symmetrical principal facade in four bays each three windows wide separated by low-relief pilasters with torch-like capitals breaking roof line (crenelated), two-story entrance porticos between middle and outside bays with shallow parapets, clipped corners and patterned brick around narrow vertical window panels, tall brick chimney, long concrete stairway down hillside (Section 7 + photo: west facade, chimney at right).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by name convergence: named 'Marsac Building', score 57.4, 7.6 m, margin 39.3, 781.2 m2 fits three-story school block.
Chosen footprint: GERS 7822cfae-0ac4-42f3-a87d-164fbf0b64d9 (Overture 2026-12-16.0, version
2), area 781.2 m2, candidate score 57.4, distance 7.6 m.
Anchor is the footprint ring vertex-mean (-111.49481510, 40.64439070),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.04 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 11.5 m, total
17.5 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
principal facade rebuilt as documented at full scale: four bays each three large windows wide per floor, separated by five full-height pilasters with trim capitals and torch finials breaking the roof line; both two-storey entrance porticos enlarged with parapets, clipped corners, narrow vertical window panels, patterned-brick trim bands, doors and grounded entrance steps; chimney rebuilt as a full-scale brick stack seated to the ground; terracotta coping band. Oversize trace: documented school block modelled within it, held status unchanged.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Marsac Elementary School (85000815)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 2.5, openings 2.5, features 2.5, materials 3.5, footprint-fit 2.5 (mean 2.70)
Verdict: HELD
Largest discrepancy: Principal facade four bays x three windows with pilasters/porticos is replaced by small regular window grid; chimney is a thin pole and stair/portico wedge floats visually.
footprintProblem: too-big
Regression check: Flat roof is flat and block grounded, but silhouette/window rhythm do not match documented facade; no open porch issue.
Justification: Yellow-brick three-storey block and name match, but facade system, porticos and scale are below bar.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Principal facade four bays x three windows with pilasters/porticos is still not legible as that system; block proportions (bbox 36.4x44.4 m, 17.7 m high) are oversize for the 781.2 m2 trace.
footprintProblem: too-big
Regression check: Vs stage 3: pilaster capitals/torch finials, enlarged porticos, terracotta coping and full-scale grounded chimney added; flat roof flat and block grounded, but window grid remains small/regular rather than documented bays.
Justification: Yellow-brick three-storey school block and name match, but facade system, scale and footprint-fit are below the bar, so HELD.
