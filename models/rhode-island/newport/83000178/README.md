---
nrhp_ref: '83000178'
name: Seamen's Church Institute of Newport
state: rhode-island
county: Newport
city: Newport
address: 18 Market Square
gers_id: 30d9eb0c-73b1-487b-8817-92ebd650d47c
overture_version: 3
status: finished
lon: -71.3157127
lat: 41.4867981
eave_height_m: 8.4
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000178
sculpt: sculpt.py
anchor:
  lon: -71.3157127
  lat: 41.4867981
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005194957032d451c0cae59a5d52be44406cdd17e137d451c05f63f26151be44404302469737d451c0c0ed64cb4dbe4440149bea2436d451c0fc05161b4ebe4440cd678a4a34d451c0a863df5f4ebe444098c7f54a34d451c013002da74ebe444040129b3432d451c0672c9ace4ebe4440c3ab9b4132d451c0c57652ba4fbe44405194957032d451c0cae59a5d52be4440
  bbox:
  - -71.3159106
  - 41.4867491
  - -71.3155643
  - 41.4868886
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.5
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: bb6ce746-164c-435f-ad13-09af9a90c3cd
  judge_agent: 537bd097-ff0d-4c95-9a9f-4c2443c757eb
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000178 — Seamen's Church Institute of Newport

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by rerun exit 0, sha256[:16] 055f431ac1e29df4.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Seamens Church Institute 1929-30 brick 2.5-story Georgian Revival, high podium, slate gambrel roof, parapetted end walls terminating in paired chimney stacks, high-shouldered profile; Flemish bond, string courses, gauged brick arches, moulded water table; north entrance front and west elevation symmetrical, nine bays long four wide, roughly ninety by thirty feet, nine gabled dormers north with 6/6 sash, segmental-head first/second windows cast-stone lug sills 9/9 sash below modillion cornice, twin twelve-light oculi flanking central entrance, cast-stone architrave broken segmental pediment with urn/pine cone, small single-story rear ell. Photo1 north/west: red brick, slate gambrel, white dormers, paired end chimneys.

## Match decision

Stored top b516f665 score90.0 point-in-footprint area1307.2m2 REJECTED: named Newport Harbor Hotel & Marina merged complex, far larger than documented 90x30ft=251m2. Pool reassignment 30d9eb0c v3 named Seamens Church Institute area332.1m2 h8.98, 59.2m from NRHP point, plan 27.9x12.3m incl rear ell matches documented size. Provisional name/size reassignment.
Chosen GERS 30d9eb0c-73b1-487b-8817-92ebd650d47c (Overture version 3).
Anchor = footprint ring vertex-mean (-71.31571274, 41.48679814), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor palette in `sculpt.py`,
   panelized walls (1.1 m), openings proud; Eave 8.4m/gambrel top 12.1m from 2.5-story podium building text+photo; Overture h8.98 mid-roof.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament is
bands/blocks; jerkinhead/gambrel/mansard curvature approximated with steep
gable planes where applicable. Held, publishable false, awaiting independent judge.

## Judge reviews

# JUDGE — 83000178 Seamen's Church Institute (Newport N8, independent judge, stage-3 gate)

Final scores: M/O/F/Mat/FP = 3.5/4.5/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Gambrel roof rendered as straight gable; rear elevation/rear ell largely blank brick
footprintProblem: one-of-several

Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Method: candidate = stage-3 (055f431a…); README + Section 7/photos read; own z-buffer renders vs photos. Judge did not sculpt this.

Identity: strong named reassignment — score-90 candidate correctly rejected as 1,307.2 m2 Newport Harbor Hotel merged complex vs documented 90x30 ft; chosen footprint named Seamen's Church Institute, 332.1 m2 incl. rear ell, 27.9x12.3 m, 59.2 m from NRHP point. One-of-several, but name+size convergence makes neighbour/successor risk low.
Massing/openings/features: nine-bay north front, nine gabled dormers, segmental-arch windows, central entrance with pediment block + flanking oculi, four-bay west elevation, parapet ends with paired chimneys — clear vs photo. Gambrel is a straight gable plane (noted approximation), arches taller than segmental, south/rear lower blank, rear ell oversized blank block.
Materials/footprint: explicit red brick/slate/stone trim matches; string courses present. 27.5x9.1 m main block matches documented 90x30 ft inset.
