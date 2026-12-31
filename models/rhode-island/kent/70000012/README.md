---
nrhp_ref: '70000012'
name: Armory of the Kentish Guards
state: rhode-island
county: Kent
city: East Greenwich
address: Armory and Peirce Sts.
gers_id: 11c535cb-dd40-4bdf-89b7-5e1061c83b34
overture_version: 2
status: held
held_reason: held pending review
lon: -71.45085
lat: 41.661090775
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000012
sculpt: sculpt.py
anchor:
  lon: -71.45085
  lat: 41.661090775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e5428aa6d8dc51c0ba298afc9fd444401e4c2fd6dcdc51c0a2b9a9dc9fd44440837060cddcdc51c06ec6c4419dd444404a67bb9dd8dc51c01bf67b629dd44440e5428aa6d8dc51c0ba298afc9fd44440
  bbox:
  - -71.4509788
  - 41.6610491
  - -71.4507212
  - 41.6611324
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: 2e79d2f7-0fc9-487c-bddd-cfe69f8f279c
  judge_agent: 3078d5e1-adf6-47d1-aa02-ce2683a5ebfd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000012 — Armory of the Kentish Guards

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1842 Greek Revival temple-form armory, timber frame clapboard sides, matched-board front, gable roof, painted white, about 61x30ft extended at rear 1890s (Section 7).
- West entrance front on Peirce St: shallow temple portico, Doric columns distyle in antis between panelled corner piers, plain pediment over dentilled architrave, frieze lettered KENTISH GUARDS 1774 in photo.
- Very large centre double door, dark green matched boards, diamond-headed nails diaper pattern, strap hinges; flanking large windows with similar shutters; north/south sides four very tall narrow windows each; east extension normal windows three levels.

## Match decision

REASSIGNED by name+size: rejected nearest a9871c3d score 35.2 dist 4.8m area 47.2m2 and neighbours 5022400c/First Baptist Church 1e288f37/Dr Peter Turner House 2b570319 at NRHP point (Armory/Peirce corner, point ~148m north of building). Chosen 11c535cb named 'Armory of the Kentish Guards' in Overture, 21.3x8.9m/184.8m2 matching documented 61x30ft (18.6x9.1m)+portico, west temple front. Identity: confident by name/size, NRHP point erroneous.
Chosen GERS 11c535cb-dd40-4bdf-89b7-5e1061c83b34 (Overture version 2, score 25.0, dist 147.9m, area 184.8m2).
Anchor = footprint ring vertex-mean (-71.45085, 41.661090775), never the
NRHP point (-71.45076127399994, 41.66246492500005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/pediment ridge 9.4m from temple-form drill hall in photo; Overture ML height 4.21m rejected as under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

## Judge reviews

# Judge review — 70000012 Armory of the Kentish Guards

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 4.0 (mean 3.70)
Verdict: PASS
Largest discrepancy: Green accent misplaced as a continuous base band; frieze lettering and diaper-pattern door/shutters only suggested by plain boxes
footprintProblem: false - named Overture footprint, 21.3x8.9 m matches documented 61x30 ft plus portico; NRHP point ~148 m in error, identity confident by name/size

Justification: Temple-form long block, west distyle-in-antis portico with corner piers, Doric columns, dentil brackets and pediment all present and read against nomination front photos. Four very tall narrow side windows per side and east-extension levels match text. White clapboard correct; dark-green should be confined to door/shutters, not foundation band. Regression/detail: regular tall windows preserved, no invented ornament beyond frieze band; silhouette detail (pediment, not spire/finial) correct.

Fixes: Remove green base band, apply green only to door/shutter panels; add strap-hinge/diaper suggestion and frieze lettering band contrast; deepen portico shadow/antis.
