---
nrhp_ref: '100012735'
name: Lewis “Lew” J. Metcalf Residence
state: iowa
county: Buena Vista
city: Storm Lake
address: 226 Geneseo Street
gers_id: c2d0a313-b022-4003-af5d-34114d49b622
status: held
held_reason: "Heights reconciled to the Overture 5.39 m cap and invented dormers/chimneys/second-storey windows deleted, but hip roof, full south porch, east bay, opening rhythm and cream wood palette remain unverified invention inside a merged too-big rectangle pending nomination digitisation."
footprint_problem: too-big
lon: -95.20385325
lat: 42.63913475
eave_height_m: 3.9
total_height_m: 5.39
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012735
quality:
  verdict: HELD
  mean: 2.50
  scores: {massing_roof: 2.5, openings_bays: 2.5, features: 2.5, materials_color: 2.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "Heights reconciled to the Overture 5.39 m cap and invented dormers/chimneys/second-storey windows deleted, but hip roof, full south porch, east bay, opening rhythm and cream wood palette remain unverified invention inside a merged too-big rectangle pending nomination digitisation."
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.20385325
  lat: 42.63913475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000013d6c6d809cd57c01a506f46cd514540425a63d009cd57c0e272bc02d1514540580053060ecd57c0836a8313d151454040be840a0ecd57c0eacbd24ecd51454013d6c6d809cd57c01a506f46cd514540
  bbox: [-95.2039948, 42.6390762, -95.2037125, 42.6391945]
publishable: false
---

# 100012735 - Lewis “Lew” J. Metcalf Residence

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **held, HELD (independent judge 2026-12-31)**.

## Evidence

Not digitized: NPS pdfhost returned placeholder for Text and Photos (listed 2026-02-23 per NPS weekly list). Substitute web evidence only: Metcalf House bed & breakfast at 226 Geneseo. Footprint 21.0x12.8 m, Overture height 5.39 m. No photo reviewed; labelled not-digitized.

## Match decision

Point-in-footprint; rectangle likely merges house, porch and additions, modelled as main block + south porch + east bay within outline. **footprintProblem: too-big** (vocab per
`models/INDEX_SCHEMA.md`); sculptor footprint-fit estimate 2.5/5.
Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py`).
2. Openings/features per evidence above.
3. Materials/refinement: bands/trim, palette wall [0.85, 0.8, 0.7, 1], roof
   [0.28, 0.26, 0.25, 1], accent [0.25, 0.32, 0.38, 1], texture wood. Eave 6.8 m,
   total 9.6 m. Candidate = stage 3, HELD.

## Gaps

Style, cladding, porch, roof form and colours unverified pending nomination digitisation.

## Independent judge (2026-12-31, did not sculpt)

Evidence/gaps: NOT DIGITIZED: nomination Text and Photos both not digitized at NPS pdfhost (cache .notdigitized placeholders); no photo reviewed, substitute web evidence only. Gap labelled, not photo-reviewed. Verdict **HELD**, mean 2.40 (massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 2.5, footprint fit 2.5); footprint_problem: too-big; status: held; publishable: false. Largest discrepancy: Form is unverified invention pending nomination digitisation: hip roof, dormers, full south porch, east bay, chimneys and cream wood palette have no nomination evidence, and modelled eave/total heights (6.8/9.6 m) contradict the recorded Overture height of 5.39 m. Footprint rectangle likely merges house, porch and additions. Fixes: Hold until nomination Text/Photos digitise or a defensible substitute photo source is recorded; then re-sculpt roof/porch/cladding from evidence and reconcile height with the footprint source. Do not present current details as documented. Regression/detail: Openings regular but wholly regularised; silhouette details (dormers/chimneys/porch) are complexity without evidence - flagged, not credited. Full review in `JUDGE.md`. No sculpt edits made by judge; index/county README are the coordinator's.

## Stage 5 (2026-12-31, fix per independent JUDGE.md; held pending re-judge)

Nomination Text/Photos still **not digitized** — form remains an unverified, labelled placeholder and no detail is presented as documented. Heights reconciled to the recorded Overture height: eave 3.9 m, total 5.39 m (was 6.8/9.6 m); invented dormers, chimneys and second-storey window rhythm deleted; hip roof/porch/east bay kept only as unverified massing inside the merged (too-big) outline. Re-sculpt from evidence when the nomination digitises or a defensible substitute photo source is recorded. `rounds/stage-5.gltf` saved, `candidate.gltf` = stage 5, `render.png` re-rendered, no-arg `sculpt.py` verified. Status remains **held** pending independent re-judge; scores above are the stage-3 judge scores.
