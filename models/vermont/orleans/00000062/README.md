---
nrhp_ref: '00000062'
name: Lakeview Inn
state: vermont
county: Orleans
city: Greensboro
address: 295 Breezy Ave.
gers_id: b343e168-1e20-4657-98da-da7cc51351a9
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Veranda half-wall/lattice
  render near-black (accent) against the light shingled half-wall in photos 1/7, so the unifying front
  feature reads as a dark band; side/rear elevations remain comparatively sparse with large blank wall
  planes, the 10-bay garage is unmodelled, and identity remains assumptive-nearest. Dense regular front
  fenestration, polygonal bay and fenestrated rear annexes fix the stage-3 sparsity with no window-rhythm
  regression.
lon: -72.2980247625
lat: 44.57187585
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000062
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Veranda half-wall/lattice
    render near-black (accent) against the light shingled half-wall in photos 1/7, so the unifying front
    feature reads as a dark band; side/rear elevations remain comparatively sparse with large blank wall
    planes, the 10-bay garage is unmodelled, and identity remains assumptive-nearest. Dense regular front
    fenestration, polygonal bay and fenestrated rear annexes fix the stage-3 sparsity with no window-rhythm
    regression.
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
footprint_problem: 'complex: footprint merges 1872 core, south ell, c.1887 2.5-story addition, rear annexes
  and veranda; 10-bay garage is a separate footprint and not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.2980247625
  lat: 44.57187585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000001e6d1cb1161352c08eb27e333149464068bbf891111352c0950b957f2d4946407469b235111352c03c4aca822e494640b06df6ac101352c0a1fbcd1f2e4946402d8fda69101352c0dc9db5db2e494640aac42bff101352c0dc27ec472f494640bc49c274101352c00ba650cc30494640ea20af07131352c045b8c9a83249464062e41bc0111352c0a36cdb4136494640684293c4121352c0de0ec3fd3649464068e66e7c121352c0fb69edc7374946403140a209141352c0d15ad1e63849464090453fbf141352c0c099f3e736494640ea036e82141352c085af54bc3649464007ec6af2141352c014cc988235494640ae16331d151352c0977ca2a1354946401e6d1cb1161352c08eb27e3331494640
  bbox:
  - -72.29826
  - 44.571701
  - -72.2978768
  - 44.572049
publishable: false
---

# 00000062 — Lakeview Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with the nomination
photos. **Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- Rambling wood inn: central 1.5-story west-facing gable-front 1872 core with polygonal bay window and southern ell; ell enlarged to 2 stories c.1887 connecting to a 2.5-story gable-front addition also facing west; rear shed-roofed annexes c.1950/c.1965.
- Clapboard siding, sheet-metal/asphalt roof, granite/fieldstone/brick foundation, corner pilasters, box cornice, gable returns, peaked window lintels, twin gable dormers.
- 1-story Colonial Revival veranda unifies front facade: Tuscan columns on flared shingled half-wall, lattice skirt, wide apron rail. Photos 1-3 show two gable fronts linked by ell behind full-width veranda.

## Match decision

Chosen b343e168 score32 dist8.0m area561: L-shaped rambling footprint is the inn; rejected a6e452d3 (48.5m2, 12m) as outbuilding/garage fragment and 715c4de6 (37.5m) as neighbour. Anchor = footprint ring vertex-mean (-72.2980247625, 44.57187585), never the
NRHP point (-72.29814470899998, 44.57169148400004). Identity: assumptive-nearest (score 32, 8.0m, rambling L footprint matches inn complex; no name on footprint).
Footprint problem: complex: footprint merges 1872 core, south ell, c.1887 2.5-story addition, rear annexes and veranda; 10-bay garage is a separate footprint and not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.2m from 2.5-story gable-front addition in photos; Overture height 9.2m corroborates.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Dense regular front fenestration (core/ell/addition bays, c.1950 picture windows, gable sash); veranda rebuilt with Tuscan columns (base/capital) on flared shingled half-wall, apron rail, lattice skirt and frieze; polygonal bay prism with centre + narrow flank sash and paneled base; rear shed annexes fenestrated (regular sash, door, rear picture windows).
Regression check: regular window/bay rhythm retained, no silhouette detail invented beyond nomination text/photos; candidate.gltf == rounds/stage-5.gltf (cmp-verified), rendered with pipeline/render_gltf_png.py. Quality verdict remains PENDING independent re-judge; no self-score.
