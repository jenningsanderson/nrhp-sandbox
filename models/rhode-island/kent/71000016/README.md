---
nrhp_ref: '71000016'
name: Gen. James Mitchell Varnum House
state: rhode-island
county: Kent
city: East Greenwich
address: 57 Peirce St.
gers_id: 05bf22cb-2ac2-4ee6-92b3-03d939ca90e0
overture_version: 2
status: held
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
lon: -71.451034575
lat: 41.66368875
eave_height_m: 6.3
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000016
sculpt: sculpt.py
anchor:
  lon: -71.451034575
  lat: 41.66368875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004d15e703dddc51c07c88fce9f5d444405930968ededc51c00510e3daf5d4444059198d7cdedc51c0a2708797f1d44440839e72f1dcdc51c019e9a0a6f1d444404d15e703dddc51c07c88fce9f5d44440
  bbox:
  - -71.4510838
  - 41.6636228
  - -71.4509853
  - 41.6637547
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

# 71000016 — Gen. James Mitchell Varnum House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1773 two-storey five-bay clapboard house, two interior brick chimneys through gable-on-hip roof, coursed granite ashlar foundation, faces east toward cove (Section 7).
- Central entrance panelled door, one-storey portico: pedimented design pushed forward on fluted Ionic pilasters + free-standing unfluted Ionic columns.
- 12/12 sash heavy molded sills, first-floor projecting capping cornices, elaborate modillioned main cornice not broken out; rear stair window segmental arch 20-light; lateral bay windows rear first floor.

## Match decision

REASSIGNED: rejected top 4c6860b4 score 31.1 dist 8.9m named 'Dr. Eldredge House' (different documented mansion NW). Chosen 05bf22cb score 23.1 dist 16.9m <=25m flagged assumptive, 7.8x14.6m with 14.6m east front = five bays facing east as documented; 05f47cf6 south L-block rejected as neighbour/addition, 3261edcc small west block as outbuilding. Identity: assumptive, orientation/size convergent.
Chosen GERS 05bf22cb-2ac2-4ee6-92b3-03d939ca90e0 (Overture version 2, score 23.1, dist 16.9m, area 111.6m2).
Anchor = footprint ring vertex-mean (-71.451034575, 41.66368875), never the
NRHP point (-71.45128570999998, 41.663624551000055).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.3m/gable-on-hip ridge 9.8m from 2 storeys in nomination; Overture height 5.22m below eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

## Judge reviews

# Judge review — 71000016 Gen. James Mitchell Varnum House

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 3.5, openings/bays 4.0, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.50)
Verdict: PASS
Largest discrepancy: Gable-on-hip roof approximated by hip + inset gable cap, reading as two stacked roofs; portico columns/pediment undersized vs photo
footprintProblem: true - assumptive reassigned match (score 23.1, 16.9 m) after rejecting top candidate named Dr. Eldredge House; 14.6 m east front/orientation convergent

Justification: Two-storey five-bay east front with shutters, capping cornices, modillion brackets, central portico, two interior chimneys, rear segmental-arch stair window and lateral rear bays all present vs nomination photo/text. Shallow 7.8 m depth makes house read thin. White clapboard and granite foundation band plausible; chimneys wall-coloured not brick. Regression/detail: shutter/bay rhythm regular, no irregular windows; identity assumptive but convergent.

Fixes: Integrate gable-on-hip into single roof surface; enlarge portico with fluted pilasters/free Ionic columns; brick chimneys; verify reassigned identity to clear assumptive flag.
