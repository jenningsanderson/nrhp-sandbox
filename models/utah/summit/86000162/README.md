---
nrhp_ref: 86000162
name: Doyle, John, House
state: utah
county: summit
city: Park City
address: 339 Park
gers_id: 9f538bd4-e328-4ec4-8a8c-713b0da79735
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.49613575
lat: 40.64236785
eave_height_m: 6.6
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000162
anchor:
  lon: -111.49613575
  lat: 40.64236785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bc332438bfdf5bc0b3e501d13852444068041bd7bfdf5bc0c4d4f1f33a524440731c2e28c2df5bc0c5da296739524440c74b3789c1df5bc0b4eb394437524440bc332438bfdf5bc0b3e501d138524440
  bbox:
  - -111.4962254
  - 40.6423116
  - -111.4960461
  - 40.6424241
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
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
# Doyle, John, House (86000162)

## Evidence
Frame two-story box house (pyramid variant) c.1900, rectangular plan, pyramid roof with small decorative gable projecting from roof, hip-roof porch spanning facade wrapping recessed northeast corner on tapering piers with gable over entrance, broad single-pane transom window + door first story, two windows second story, second door off porch on north side, small shed extension off northwest corner pre-1907 (Section 7 + photo: white siding).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in cache-su3; NPS pdfhost returned HTTP 503 on 2026-12-31, so the
identical nomination PDFs were fetched from the National Archives RG-079
mirror at catalog.archives.gov, and for 84003997 from Utah SHPO). No
Mapillary imagery was used; NPS material was sufficient.

## Match decision
All listed candidates rejected: NRHP point is ~185 m east of the house (near Main St). Reassigned by exact name convergence to the unclaimed footprint named 'John Doyle House' (102.8 m2, from 84002297 candidate list, rejected there in SU-2 for 343 Park); two-story box size fits. Identity not held (name exact), point error noted.
Chosen footprint: GERS 9f538bd4-e328-4ec4-8a8c-713b0da79735 (Overture 2026-12-16.0, version
2), area 102.8 m2, candidate score 33.7, distance 6.3 m.
Anchor is the footprint ring vertex-mean (-111.49613575, 40.64236785),
never the NRHP point. Duplicate-GERS check across tranche SU-3 and against
SU-1/SU-2 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.91 to fit trace).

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

## Judge reviews

# Independent judge — Doyle, John, House (86000162)

Method: Independent critical judge (did not sculpt this model). Read repo-root SKILL.md; rendered candidate.gltf at azimuths 0 and 180 with the pipeline painter renderer (rotated copy in /tmp), distinguishing painter triangulation/X-diagonals and sort artifacts from geometry; checked glTF material palette (baseColorFactor) and bounding box/min-Y; compared cache-su3 nomination Photos and Section 7 text (NARA-mirror PDFs as cached) and README match decision. No git, Overpass, or NPS access.

Scores: massing 4, openings 3.5, features 3.5, materials 4, footprint-fit 4 (mean 3.80)
Verdict: PASS
Largest discrepancy: Decorative roof gable and shed extension are simplified.
footprintProblem: none
Regression check: Pyramid box silhouette full scale, porch wraps recessed corner and is open, stacked rhythm regular, no floating.
Justification: Exact-name footprint, two-storey box, wrap porch and white siding match; NRHP point error does not undermine footprint fit.
