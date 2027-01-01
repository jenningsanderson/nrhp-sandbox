---
nrhp_ref: '80001428'
name: "Chicago, Rock Island and Pacific Railroad: Stuart Passenger Station"
state: iowa
county: Adair
city: Stuart
address: Front St.
gers_id: c4def7bb-9394-46be-9f3c-08cdc658ceb8
status: held
held_reason: "Stage-5 fixes land (low polygonal bay roof with limestone cornice/foundation, platform slab removed, north west-end door added, gable attic windows deleted), but south/north opening counts remain regularised against the photos (four south doors plus six arched windows is a rhythm, not a recount) and the assumptive 24.7 m match leaves the bay outside the ML outline."
footprint_problem: none
lon: -94.31543875
lat: 41.5030135
eave_height_m: 3.7
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001428.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001428.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001428
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: none
  held_reason: "Stage-5 fixes land (low polygonal bay roof with limestone cornice/foundation, platform slab removed, north west-end door added, gable attic windows deleted), but south/north opening counts remain regularised against the photos (four south doors plus six arched windows is a rhythm, not a recount) and the assumptive 24.7 m match leaves the bay outside the ML outline."
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.31543875
  lat: 41.5030135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000008a7780272d9457c0a9bd88b663c04440923b6c22339457c07a39ecbe63c04440923b6c22339457c0a4349bc761c044407235b22b2d9457c0d4b837bf61c044408a7780272d9457c0a9bd88b663c04440
  bbox: [-94.3156357, 41.5029793, -94.3152542, 41.5030441]
publishable: false
---

# 80001428 - Chicago, Rock Island and Pacific Railroad: Stuart Passenger Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **held, HELD (independent judge 2026-12-31)**.

## Evidence

1868-69, long one-storey side-gable, heavy wood frame on limestone foundation, brick veneer; segmental-arched openings with brick hoods, limestone keystones/imposts/sills; rooms E-W baggage, men's waiting, ticket office, ladies' waiting; ticket office marked trackside by projecting polygonal bay. Photo viewed: dark brick long block, steep side gable, two chimneys, arched openings.

## Match decision

Index match retained (24.7 m, assumptive): 30.4x6.7 m rectangle is the long narrow station; polygonal bay not in ML outline, modelled protruding trackside (south). **footprintProblem: none** (vocab per
`models/INDEX_SCHEMA.md`); sculptor footprint-fit estimate 3.0/5.
Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py`).
2. Openings/features per evidence above.
3. Materials/refinement: bands/trim, palette wall [0.48, 0.27, 0.2, 1], roof
   [0.32, 0.29, 0.27, 1], accent [0.18, 0.2, 0.22, 1], texture brick. Eave 3.7 m,
   total 5.7 m. Candidate = stage 3, HELD.

## Gaps

Exact bay position/window count from one photo; north elevation regularised.

## Independent judge (2026-12-31, did not sculpt)

Evidence/gaps: Text+Photos digitized in cache; south/east and north elevation photos viewed. Not text-only. Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem: none; status: held; publishable: false. Largest discrepancy: Polygonal ticket bay reads as a flat-capped dark protrusion and an oversize light platform slab dominates the trackside elevation; south/north opening counts are regularised (north photo shows a west-end door the model omits) and gable-end attic windows are undocumented. Fixes: Give the bay a proper low roof/hoods with limestone keystones/imposts, shrink or remove the platform slab, recount openings from the south/north photos (add north door), and remove or evidence the gable attic windows. Regression/detail: Openings regular, no irregular-overlap regression; silhouette checked: long side-gable and two chimneys match photos, no tower/spire invented. Bay is present but under-modelled. Full review in `JUDGE.md`. No sculpt edits made by judge; index/county README are the coordinator's.

## Stage 5 (2026-12-31, fix per independent JUDGE.md; held pending re-judge)

Polygonal ticket bay given a low polygonal roof with limestone cornice band and foundation (was flat-capped); oversize platform slab removed; north west-end door added per north photo; undocumented gable-end attic windows removed. Arch openings retain limestone keystone/impost trim. `rounds/stage-5.gltf` saved, `candidate.gltf` = stage 5, `render.png` re-rendered, no-arg `sculpt.py` verified. Status remains **held** pending independent re-judge; scores above are the stage-3 judge scores.
