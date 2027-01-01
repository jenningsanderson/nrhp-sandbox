---
nrhp_ref: 84002364
name: Tretheway, William, House
state: utah
county: summit
city: Park City
address: 335 Woodside Ave.
gers_id: 8f66e0c5-271e-4fb7-ac49-ac5ea2d7c7f6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49689811
lat: 40.64232585
eave_height_m: 3.9
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002364
anchor:
  lon: -111.49689811
  lat: 40.64232585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005ce91093cbdf5bc007ea94473752444044e9c193ccdf5bc0060c37853a524440ba72ac41cedf5bc03c25315239524440020b0511cedf5bc0843353b53852444025b3d540cedf5bc0ad84ee923852444043705cc6cddf5bc0d809d407375244409de6d319cedf5bc025a71bcd365244406dc1f7a3cddf5bc032e5435035524440339875b5cbdf5bc0f6f46cb1365244404a0856d5cbdf5bc0e441c417375244405ce91093cbdf5bc007ea944737524440
  bbox:
  - -111.4969639
  - 40.642252
  - -111.4968002
  - 40.6424109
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
# Tretheway, William, House (84002364)

## Evidence
1-story frame hall-and-parlor house c.1893, gable roof sloping to rear resembling saltbox over original shed extension (four-room expansion), rectangular form, symmetrical facade door centred between two windows, porch spanning facade (centre piers possibly original, roof/side piers/balustrade later), door with small balcony in top half-story of south gable end, 1-over-1 windows (Section 7 + photo: dark siding, snow roof).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 31.9 (<34), 8.1 m, margin 2.5; 149.9 m2 fits hall-and-parlor + saltbox rear shed.
Chosen footprint: GERS 8f66e0c5-271e-4fb7-ac49-ac5ea2d7c7f6 (Overture 2026-12-16.0, version
2), area 149.9 m2, candidate score 31.9, distance 8.1 m.
Anchor is the footprint ring vertex-mean (-111.49689811, 40.64232585),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.45 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
saltbox rear slope rebuilt as one continuous roof plane from ridge to rear eave (no stepped shed junction); south-gable balcony door built full scale with balcony slab, rail and posts; wall colour lightened (baseColorFactor) so walls are not uniformly dark, with stone foundation band. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Independent judge — Tretheway, William, House (84002364)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3, features 3, materials 3, footprint-fit 2.5 (mean 3.00)
Verdict: HELD
Largest discrepancy: Saltbox rear slope dominates and south-gable balcony door is barely legible; walls too uniformly dark.
footprintProblem: unsure-match
Regression check: Facade porch open/full scale, symmetrical rhythm, no floating.
Justification: Gable/saltbox mass, facade porch and dark siding match; score 31.9/margin 2.5 keeps identity held. Identity-held: cache (Section 7/photos) does not prove identity beyond README provisional match, so stays HELD regardless of model scores.

## Re-judge (stage 5)
Method: Independent re-judge (did not sculpt/judge/fix these); read repo-root SKILL.md; rendered rounds/stage-5.gltf at azimuths 0 and 180 (plus 90/270 for the two footprint-clean candidates) and rounds/stage-3.gltf at azimuth 0 for regression, painter renderer distinguishing X-diagonal triangulation, ground-slab wedges and sort artifacts from geometry; checked glTF material palette (wall/roof/trim/accent baseColorFactor), bbox and min-Y (0.0); compared cache-su3 nomination photos/Section 7 evidence, README match decision and initial JUDGE.md. No git, Overpass or NPS access.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Saltbox rear slope still dominates the silhouette; south-gable balcony door is present but small and partly obscured by roof planes.
footprintProblem: unsure-match
Regression check: Vs stage 3: rear slope is one continuous plane, balcony slab/rail/posts added and walls lightened from uniform dark; facade porch open, symmetrical rhythm, no floating.
Justification: Gable/saltbox mass, facade porch, balcony door and siding match. Identity-held (score 31.9, margin 2.5); cache does not prove identity, so HELD.
