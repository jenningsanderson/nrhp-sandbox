---
nrhp_ref: 85000686
name: Farmington Tithing Office
state: utah
county: davis
city: Farmington
address: 108 N. Main St.
gers_id: 8d60fd15-87db-47ae-83fa-440a19affe8e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.88715082
lat: 40.98240133
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000686.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000686.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000686
anchor:
  lon: -111.88715082
  lat: 40.98240133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a224c918c4f85bc038c2fddbc07d44400bf72576c8f85bc0b53f06e1c07d4440d5569176c8f85bc068041bd7bf7d4440b14f00c5c8f85bc068041bd7bf7d44407caf6bc5c8f85bc0aaf9e06bbe7d444093951579c8f85bc0aaf9e06bbe7d44405ef58079c8f85bc058b9066cbd7d44409603e21ac4f85bc0467c2766bd7d4440a224c918c4f85bc038c2fddbc07d4440
  bbox:
  - -111.8872541
  - 40.9823425
  - -111.8869688
  - 40.9824487
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000686 — Farmington Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1907-09 one-story brick tithing office Type No.3: pyramid roof (extended to hip over 1960s rear fire-station addition), projecting gabled pavilion centered on facade with round-arch opening + semicircular vent + corner pilasters, paired 1-over-1 windows each side, string course, brick dentils, rock-faced relieving arches, small domed cupola, two angled doors under pavilion, two fire bays south side of addition. Photo p.1 viewed (west facade).

## Match decision

REASSIGNED: NRHP point is ~1.0 km north of 108 N Main (at 400-North latitude); all listed candidates there rejected. True building at Main/100 North corner (secondary coords 40.982389,-111.887139) is this 270 m2 footprint 26x12 m, centroid 2 m from those coords, west facade to Main; accepted by address/corner/size convergence. Chosen GERS 8d60fd15-87db-47ae-83fa-440a19affe8e, score None, dist None m,
area 269.8 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88715082, 40.98240133), never the NRHP
point [-111.887177426, 40.99144489500003]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.2 m, total 7.4 m. Eave 4.2/total 7.4 m from Section 7 stories + photo proportions; Overture height 4.804487228393555.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Enlarged projecting pavilion to photo scale (round-arch opening, semicircular vent, corner pilasters, angled doors), pyramid roof over office block distinct from lower fire-station addition hip with phase break, larger domed cupola, paired facade windows, two fire bays on south addition; cut dense side windows. Secondary-coords source not found in cache (see README note).

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

Secondary-coords attribution (stage-5 check): the coordinates 40.982389,-111.887139
appear in the UT-15 evidence cache only as an assertion in `cache-ut15/gen.py`
(and as the matched footprint location in the Utah match/Overture caches); no
primary source for them was findable in cache-ut15. They are therefore cited
here as unattributed secondary coordinates, corroborated independently by the
108 N. Main address / Main-100 North corner / Farmington grid latitude and
footprint size convergence recorded above - not as a sourced locator.

## Judge reviews

# Independent judge — 85000686 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Reassignment ACCEPTED (not identity-held): NRHP point ~1 km north is wrong; secondary coords 40.982389,-111.887139 fall 2 m from this footprint centroid, 108 N Main lat 40.98240 matches 100-North grid records (Wilcox/Burns-Wood ~40.98233) and Main/100N corner + 270 m2/24x12 m size converge. Caveat: README does not attribute secondary-coords source; cite it.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Projecting pavilion and domed cupola underscale; pyramid roof lost in long hip over fire-station addition; paired facade windows/round arch weak
footprintProblem: none
Fix instructions: Enlarge pavilion to photo scale with round-arch opening/vent/pilasters, pyramid over office block distinct from addition hip, bigger cupola, paired windows, fire bays south

Regression/detail check: candidate.gltf is byte-identical to rounds/stage-3.gltf;
stages 1-3 only, no prior judge round to regress from. Detail pass vs Section
7/photo silhouette (porches, dormers, chimneys, gables, signature features)
is reflected in features score above; no complexity-without-evidence beyond
dense regular side windows noted where applicable. Pass bar mean>=3.5, no
category <3, footprint>=3; identity-held models stay HELD unless proven.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Evidence: cache-ut15
nomination Text/Photos p.1 thumb (97001324 text-only, photo not digitized;
85001141 photo interior, exterior from Section 7), README evidence/fix claim,
rounds/stage-5.gltf rendered az0 (contact sheet) + az90/az180/az270 elevations,
palette from glTF materials (wall/roof/trim/accent only — second-phase
materials collapse to cream trim, capping materials where phases differ);
candidate.gltf hash-identical to rounds/stage-5.gltf. Window shards in the
painter renderer not counted; invented/blank elevations counted.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Cream fire-station addition with crude black fire bays dominates; paired facade windows reduced to single arches, cupola still small
footprintProblem: none
Regression check: Improved pavilion arch/vent and pyramid-vs-hip phase break; addition material/fire-bay crudity is a stage-5 weakness, not a stage-3 regression in massing.
Justification: Reassignment accepted per first judge; pavilion reads at az270, but addition palette/openings and underscale cupola keep mean below bar. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
