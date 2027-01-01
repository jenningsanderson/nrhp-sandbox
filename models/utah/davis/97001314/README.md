---
nrhp_ref: 97001314
name: Harris--Tingey House
state: utah
county: davis
city: Centerville
address: 269 E. Center St.
gers_id: 915cdb18-5443-4ad4-8e31-d38e3cacd6b7
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.87506166
lat: 40.91735284
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001314
anchor:
  lon: -111.87506166
  lat: 40.91735284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005fac14a7fff75bc0293c0dbd6a754440a78988acfff75bc063be17ba6d754440ede75e7102f85bc0d40330af6d754440cf89986d02f85bc08253c48e6b754440d591239d01f85bc0d5511f926b754440ac12769b01f85bc0ed7f80b56a7544405fac14a7fff75bc0293c0dbd6a754440
  bbox:
  - -111.8751491
  - 40.917319
  - -111.8749788
  - 40.9174111
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001314 — Harris--Tingey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1869 one-story Classical stone hall-parlor, symmetrical facade, fieldstone uncoursed no quoins, small gable porch between front windows over central entry, sandstone lintels/sills, simple cornice, gable-end brick chimneys, rear brick/vinyl additions. Photo p.1 viewed (south facade, central gable porch).

## Match decision

Point-in-footprint score 90, 0.0 m, 131 m2; accepted. Chosen GERS 915cdb18-5443-4ad4-8e31-d38e3cacd6b7, score 90.0, dist 0.0 m,
area 131.2 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87506166, 40.91735284), never the NRHP
point [-111.87514232399997, 40.917399137000075]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.6 m, total 5.8 m. Eave 3.6/total 5.8 m from Section 7 stories + photo proportions; Overture height 4.512678146362305.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Independent judge — 97001314 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint, accepted.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Central gable porch rendered as flat slab; rear additions merged
footprintProblem: none
Fix instructions: Gabled entry porch between windows, distinguish rear brick/vinyl additions

Regression/detail check: candidate.gltf is byte-identical to rounds/stage-3.gltf;
stages 1-3 only, no prior judge round to regress from. Detail pass vs Section
7/photo silhouette (porches, dormers, chimneys, gables, signature features)
is reflected in features score above; no complexity-without-evidence beyond
dense regular side windows noted where applicable. Pass bar mean>=3.5, no
category <3, footprint>=3; identity-held models stay HELD unless proven.
