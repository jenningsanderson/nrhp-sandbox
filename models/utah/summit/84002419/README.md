---
nrhp_ref: 84002419
name: Williams, Nathaniel J., House
state: utah
county: summit
city: Park City
address: 945 Norfolk Ave.
gers_id: 0994de85-e85a-46d1-b897-6a28e45b1998
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.5013197
lat: 40.64791363
eave_height_m: 4.3
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002419
anchor:
  lon: -111.5013197
  lat: 40.64791363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003157ab1b14e05bc06273c410ef5244406006befd14e05bc0c604ebeef052444065d4c62217e05bc068ee7c9aee5244403625b44016e05bc06f9d7fbbec5244403157ab1b14e05bc06273c410ef524440
  bbox:
  - -111.5014121
  - 40.6478495
  - -111.5012273
  - 40.6479777
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Williams, Nathaniel J., House (84002419)

## Evidence
1.5-story frame pyramid-house variant c.1896, larger rectangular six-room version, truncated hip roof, hip-roof porch spanning facade, symmetrical facade door centred between pairs of double-hung windows, dormers piercing roof on east, west and south sides, battered concrete piers, dugout basement (Section 7 + photo: dark siding, two dormers visible, chimney).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 105.5 m2, margin 56.8; rectangular pyramid variant fits trace.
Chosen footprint: GERS 0994de85-e85a-46d1-b897-6a28e45b1998 (Overture 2026-12-16.0, version
1), area 105.5 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.50131970, 40.64791363),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.92 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.3 m, total
7.95 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Independent judge — Williams, Nathaniel J., House (84002419)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3, features 3.5, materials 3.5, footprint-fit 4 (mean 3.50)
Verdict: PASS
Largest discrepancy: Dormers are small and facade paired-window rhythm is not visible from rendered azimuths.
footprintProblem: none
Regression check: Truncated-hip silhouette full scale, hip porch open, side rhythm regular, no floating.
Justification: Point-in-footprint rectangular pyramid variant, dormers, porch and dark siding match.
