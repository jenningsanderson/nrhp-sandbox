---
nrhp_ref: 91001819
name: VanFleet Hotel
state: utah
county: davis
city: Farmington
address: 88 E. State St.
gers_id: 8400273a-88b4-4ed9-ab3d-d04872dab55e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.88588776
lat: 40.97997408
eave_height_m: 7.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001819
anchor:
  lon: -111.88588776
  lat: 40.97997408
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9435612b4f85bc081d7c2876d7d4440a63fa0d8aff85bc0515326906d7d44408efdd1dcaff85bc07e079a2a737d4440a4a3c112b4f85bc0e947c329737d4440d9435612b4f85bc081d7c2876d7d4440
  bbox:
  - -111.8859908
  - 40.9799051
  - -111.8857328
  - 40.9800771
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001819 — VanFleet Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

VanFleet Hotel: 1860s two-story native-rock double-cell, east facade 4 openings main floor / 3 upper, bilateral symmetry; late-19th-c. rock tavern additions west; 1913 renovation doubled floor area, added third level, wood-frame pebble-dash stucco, cobblestone covered porches all four sides with cobblestone columns; 1953 second story over south porch. Photo p.1 viewed (SE corner, stone block + porches + upper level).

## Match decision

Nearest candidate 15.1 m, score 24.9, 410 m2; identity_held: Overture splits the hotel into two abutting Esri rectangles (this north half + 502 m2 south half sharing an edge); Chevron candidates east rejected by name. Model main stone block + third level within north footprint, split flagged, south half not filled. Chosen GERS 8400273a-88b4-4ed9-ab3d-d04872dab55e, score 24.9, dist 15.1 m,
area 410.1 m2, sources ['Esri Community Maps'], name None.
Anchor = footprint ring vertex-mean (-111.88588776, 40.97997408), never the NRHP
point [-111.88559663799998, 40.97992658100003]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 7.2 m, total 10.2 m. Eave 7.2/total 10.2 m from Section 7 stories + photo proportions; Overture height None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Modelled documented north-half subset explicitly (south half is a separate GERS footprint, not filled; identity/split remains HELD): 1913 third level set back in stucco trim material with its own hip, cobblestone porch piers + porch roofs east/south/north, east facade 4-over-3 openings, 1953 second story over south porch; cut dense windows.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 91001819 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held: split Esri trace, score 24.9; not proven, stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Only north half of split hotel trace modelled; 1913 third level flush/invisible, cobblestone porches/columns absent
footprintProblem: too-small
Fix instructions: Resolve split footprint (both halves or documented subset), set back/raising third level in stucco, cobblestone porch piers all sides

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

Re-judge scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Only north half of split hotel trace modelled; identity/split unproven
footprintProblem: too-small
Regression check: Improved (set-back stucco third level, porch piers/roofs, 4-over-3 east openings); no regression.
Justification: Layered stone/stucco hotel with porches now reads well, but identity-held split footprint (fit 2) bars passage. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
