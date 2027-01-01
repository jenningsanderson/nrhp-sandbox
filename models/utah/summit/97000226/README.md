---
nrhp_ref: 97000226
name: Grix, John, Cabin
state: utah
county: summit
city: Kamas
address: .25 mi W of UT 150, approximately 20 mi. NE of Kamas
gers_id: 48c8dfbf-18eb-4e65-b9a7-2a786fd9db24
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -110.95782588
lat: 40.68063208
eave_height_m: 4.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000226
anchor:
  lon: -110.95782588
  lat: 40.68063208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a450bb044cbd5bc0c0fdca94205744401476f63a4ebd5bc0c02bddb820574440086c184f4ebd5bc0565348e81d574440a3daf1704cbd5bc0d3a23ec91d5744409846dd184cbd5bc0c1655fc31d574440a450bb044cbd5bc0c0fdca9420574440
  bbox:
  - -110.9579046
  - 40.6805958
  - -110.9577648
  - 40.6806861
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: a95fcb93-68cc-41fc-ad76-13f7d1d9e76b
  judge_agent: e410a1ea-c85c-463c-9b0e-3d241a90a8d6
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Grix, John, Cabin (97000226)

## Evidence
Log cabin 1922-25 at Trial Lake, square 30x30 ft plan, two stories (second level in roof), clipped-gable/hip front roof section with gable rear, screened sleeping porch across upper front, paired casement windows, stone chimney on side slope, log walls, stone foundation, entrance porch/steps (Section 7 + floor plans + photo: dark log walls in trees).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
Candidate 0 accepted by exact name convergence: named 'John Grix Cabin', despite 290.1 m distance from erroneous NRHP point (score 16.7); 108.5 m2 trace includes porch/deck around 30x30 ft cabin. Identity not held (name exact).
Chosen footprint: GERS 48c8dfbf-18eb-4e65-b9a7-2a786fd9db24 (Overture 2026-12-16.0, version
1), area 108.5 m2, candidate score 16.7, distance 290.1 m.
Anchor is the footprint ring vertex-mean (-110.95782588, 40.68063208),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.6 m, total
8.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain stone texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Judge reviews

# Independent judge — Grix, John, Cabin (97000226)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint-fit 3.5 (mean 3.50)
Verdict: PASS
Largest discrepancy: Screened upper sleeping porch is not clearly screened and plan reads longer than square 30x30 ft.
footprintProblem: none
Regression check: Cabin silhouette full scale, entrance porch open/grounded, paired casements regular, no floating.
Justification: Exact-name cabin, dark log walls, clipped/hip front, gable rear and stone chimney match.
