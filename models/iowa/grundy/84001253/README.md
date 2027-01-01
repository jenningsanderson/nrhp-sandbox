---
nrhp_ref: '84001253'
name: Chris Neessen House
state: iowa
county: Grundy
city: Wellsburg
address: 601 E. 4th St.
gers_id: fd836488-52db-4147-823e-0dc692d95ba2
status: finished
held_reason: null
footprint_problem: one-of-several
lon: -92.92486314
lat: 42.43432811
eave_height_m: 7.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001253
  nomination_digitized: true
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: one-of-several
  held_reason: null
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.92486314
  lat: 42.43432811
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b000000101bd1e2313b57c0d1be034d953745400bd7fe29303b57c08af898599537454053b4722f303b57c0596ec4ee9637454018714bf52e3b57c02aea27f796374540dccbc7ff2e3b57c0cfda6d179a374540e71489ae303b57c016a1d80a9a374540cfd2bab2303b57c05d05e7429b374540b0822914333b57c0284e49319b374540390a1005333b57c0e3c798bb963745408d98d9e7313b57c0b343fcc396374540101bd1e2313b57c0d1be034d95374540
  bbox:
  - -92.9249926
  - 42.4342438
  - -92.9247411
  - 42.4344257
publishable: true
---

# 84001253 - Chris Neessen House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

Nomination Section 7 read: 1916 Prairie School, Howard B. Burr; irregular plan 68x56 ft; dark brick veneer over tile, five-foot eaves, low-pitched red tile roof, stone water-table/ribbon bands, heavily pilastered one-story front/side terraces (enclosed) broadening short two-story south/west wings, large double-hung sash, beveled-glass front door with sidelights, bracketed corner porch, large central chimney with stone cap, north third wing with second-story terraced porch. Photos viewed confirm low hip roof, enclosed front terrace with window band, entry porch. Match: candidate fd836488 point-in-footprint, 314 m2 irregular outline matching 68x56 ft plan. footprintProblem: outline merges terraces/wings into one polygon; terrace vs two-story split modelled from Section 7/photos, second contributing building (garage) not modelled.

Footprint: Overture 2026-12-16.0 GERS `fd836488-52db-4147-823e-0dc692d95ba2` v2,
314.0 m2. Anchor is the footprint ring vertex-mean
(-92.92486314, 42.43432811), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination digitized at NPS pdfhost: true
(Text/Photos PDFs fetched cache-first and read/viewed).

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 2.5, footprint fit 3.5); footprint_problem: one-of-several; status: held. Largest discrepancy: Walls render pale tan vs documented dark brick veneer (red tile low hip and 5-ft eaves read well); stone water-table/ribbon bands and pilastered terraces understated. Second contributing building (garage) not modelled. Fixes: Darken brick, add stone bands/water-table and terrace pilasters, bracketed corner porch; model or explicitly scope-out garage. Regression/detail: Terrace window band regular; low Prairie hip silhouette correct, central chimney present. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Darkened to documented dark brick veneer (WALL 0.30/0.16/0.12, wall factor now written); stone water-table and ribbon bands strengthened, terrace pilasters with capitals + bracketed terrace cornice. Second contributing building (garage) explicitly scoped out of this model (not in footprint modelled here). Regression: windows regular, red-tile low hip/5-ft eaves unchanged. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **PASS**, mean 3.50 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5); footprint_problem: one-of-several; status: finished; publishable: true. Prior mean 3.20 (+0.30). Largest discrepancy: Improved features/materials (+0.5/+1.0): dark brick, stone water-table/ribbon bands, terrace pilasters/bracketed cornice now read. Windows regular, red-tile low hip/5-ft eaves unchanged, no regression. Garage explicitly scoped out (footprint_problem one-of-several retained). Fixes: Optional: model second contributing garage separately or keep explicit scope-out; soften near-black brick slightly. Regression/detail: Improved features/materials (+0.5/+1.0): dark brick, stone water-table/ribbon bands, terrace pilasters/bracketed cornice now read. Windows regular, red-tile low hip/5-ft eaves unchanged, no regression. Garage explicitly scoped out (footprint_problem one-of-several retained). Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
