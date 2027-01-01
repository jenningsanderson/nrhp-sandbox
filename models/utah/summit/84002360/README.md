---
nrhp_ref: 84002360
name: Sullivan, James R. and Mary E., House
state: utah
county: summit
city: Park City
address: 146 Main St.
gers_id: 7290e64b-868b-4c76-b1e8-cb7f6d412e07
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49406283
lat: 40.64031055
eave_height_m: 6.4
total_height_m: 9.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002360
anchor:
  lon: -111.49406283
  lat: 40.64031055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e9656f84a0df5bc0bd2fd39bf651444013132faaa0df5bc006e8082af4514440d3156c239edf5bc0d1d446d0f3514440f15c29159edf5bc02f1fffbbf4514440c70e2a719ddf5bc07dea58a5f4514440c1c41f459ddf5bc0757dd580f7514440d800b6cd9edf5bc040225cb7f7514440975643e29edf5bc0a08cf161f6514440e9656f84a0df5bc0bd2fd39bf6514440
  bbox:
  - -111.4941812
  - 40.6402531
  - -111.493974
  - 40.6403722
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: ecda199b-fcfc-41f6-987a-639efc641764
  rejudge_agent: b1ffd9a3-7dbc-47b9-88d9-b99b300c0075
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Sullivan, James R. and Mary E., House (84002360)

## Evidence
Two-story frame T/L cottage c.1892, gable roofs, one room deep, distinctive two-part window bay on cross-wing first floor with paired 1-over-1 windows, Victorian molding/corner blocks/pediment, single window centred over bay, two original front entrances (cross-wing door later enclosed in drop siding, stem-wing door flanked by single window), identical window in south gable end, in-period rear extension (Section 7 + 1988 move documentation/photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 35.6, 4.4 m, margin only 4.0, and the house was moved 75 ft south along Main St in 1988 (SHPO letter + site map in nomination file), so point/trace correspondence is provisional; 161.3 m2 fits two-story T/L + rear extension.
Chosen footprint: GERS 7290e64b-868b-4c76-b1e8-cb7f6d412e07 (Overture 2026-12-16.0, version
2), area 161.3 m2, candidate score 35.6, distance 4.4 m.
Anchor is the footprint ring vertex-mean (-111.49406283, 40.64031055),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.4 m, total
9.55 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
distinctive two-part cross-wing bay built full scale (projecting bay, paired 1-over-1 windows, pediment roof, trim band/corner blocks, single window centred above); paired entrances made legible — enclosed cross-wing door panelled in siding with trim outline, stem-wing door given hood, steps and transom band. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Sullivan, James R. and Mary E., House (84002360)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3, features 3, materials 3.5, footprint-fit 2.5 (mean 3.10)
Verdict: HELD
Largest discrepancy: Distinctive two-part cross-wing bay and paired entrances are not clearly legible.
footprintProblem: unsure-match
Regression check: Two-storey T/L silhouette full scale, porch open, openings regular, no floating.
Justification: Form, white siding and rear extension match; 1988 move plus margin 4.0 keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Two-part cross-wing bay and paired entrances are present but compressed at the facade corner and only weakly legible at these azimuths.
footprintProblem: unsure-match
Regression check: Vs stage 3: projecting bay with paired windows/pediment and panelled/hooded entrances added; T/L silhouette full scale, porch open, no floating.
Justification: Two-storey T/L form, white siding, bay and rear extension match. Identity-held (1988 move, margin 4.0); cache does not prove identity, so HELD.
