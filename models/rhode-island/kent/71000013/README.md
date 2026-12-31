---
nrhp_ref: '71000013'
name: John Waterman Arnold House
state: rhode-island
county: Kent
city: Warwick
address: 11 Roger Williams Ave.
gers_id: a5778014-1e04-48ac-b2e4-4cda77d58e9f
overture_version: 2
status: held
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
lon: -71.39828225
lat: 41.755137575
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000013.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000013.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000013
sculpt: sculpt.py
anchor:
  lon: -71.39828225
  lat: 41.755137575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000014a80f6e7cd951c00e93baaea9e0444060257a747ed951c0320d79baa9e04440d1819b7b7ed951c039a80e03a7e04440850431757cd951c0abed26f8a6e0444014a80f6e7cd951c00e93baaea9e04440
  bbox:
  - -71.3983449
  - 41.7550955
  - -71.3982196
  - 41.7551797
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: 2e79d2f7-0fc9-487c-bddd-cfe69f8f279c
  judge_agent: 3078d5e1-adf6-47d1-aa02-ce2683a5ebfd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000013 — John Waterman Arnold House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Pre-1800 2.5-storey four-bay (photo shows five upper openings) gable-roof clapboard farmhouse, stone foundation, facing south, five-room plan, large central brick chimney (Section 7).
- Two-storey 19th-century ell to rear; six-light sash, wide flat Greek Revival entrance, six-panel door with sidelights. Photo: white clapboard, central chimney, rear ell with own chimney, gable end two bays + attic window.

## Match decision

Chosen a5778014 score 37.5 dist 2.5m area 93.2m2 (10.4x9.3m, depth fits main+rear ell merged), margin 2.7 over adjacent similar house 27e8edb3 west (73.5m2, 7.5m deep, too shallow for main+ell) - flagged provisional identity. Rejected bbb03b14/c7680b59 as neighbours.
Chosen GERS a5778014-1e04-48ac-b2e4-4cda77d58e9f (Overture version 2, score 37.5, dist 2.5m, area 93.2m2).
Anchor = footprint ring vertex-mean (-71.39828225, 41.755137575), never the
NRHP point (-71.39835534299993, 41.75507554300003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/ridge 9.0m from 2.5 storeys in nomination/photo; Overture ML height 4.12m rejected as under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

## Judge reviews

# Judge review — 71000013 John Waterman Arnold House

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 4.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.50)
Verdict: PASS
Largest discrepancy: Greek Revival entrance surround reduced to a plain slab; sidelights/flat wide trim not modelled
footprintProblem: true - provisional identity, margin only 2.7 over adjacent similar house; chosen 10.4x9.3 m outline fits main+rear ell depth, neighbour too shallow

Justification: 2.5-storey gable farmhouse, five upper front openings over four-bay/central-door front (photo/text tension retained), central brick chimney, two-storey rear ell with own chimney, gable attic windows and stone foundation band all read vs nomination photo. White clapboard correct. Openings regular, no regression; identity provisional but size/depth convergent. Render judge-render.png vs cache-kent-2 photo.

Fixes: Model wide flat entrance surround with sidelights; confirm identity vs adjacent house by address/aerial to clear provisional flag.
