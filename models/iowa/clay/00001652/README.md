---
nrhp_ref: '00001652'
name: Logan Center School No.5
state: iowa
county: Clay
city: Dickens
address: Jct. of 420th St. and 310th Ave.
gers_id: f11ad51f-3caa-4746-a643-1399966137b7
status: held
held_reason: "Independent stage-5 re-judge HELD below bar (mean 3.10): side bank of three present but windows oversize dark panels, white 4/4 sash/shutters not legible; entry door fragmented."
footprint_problem: none
lon: -94.97336637
lat: 43.03953625
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001652.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001652.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001652
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 2.5, features: 3.0, materials_color: 3.0, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "Independent stage-5 re-judge HELD below bar (mean 3.10): side bank of three present but windows oversize dark panels, white 4/4 sash/shutters not legible; entry door fragmented."
  review_status: "independent stage-5 re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.97336637
  lat: 43.03953625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000804f62c64abe57c0334c12f010854540c10aa6504cbe57c01533672211854540bb33c97e4cbe57c07675221c0e854540b0181af44abe57c0948ecde90d854540804f62c64abe57c0334c12f010854540
  bbox: [-94.97341918945312, 43.039485931396484, -94.97331237792969, 43.039588928222656]
publishable: false

---

# 00001652 - Logan Center School No.5

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held** - stage-5 fix held pending independent re-judge; prior independent judge redo 2026-12-31 Iowa W3-1, mean 3.10, HELD (see JUDGE.md).

## Evidence

Section 7: 1895 one-storey country school, gable roof cedar shingles, white clapboard, bank of three shuttered 4/4 windows east and west, brick chimney at north end, concrete stoop two steps, small entryway (coat room), concrete foundation. Woodshed east, privy rear (not modelled). Photos: south gable entry vestibule, shuttered side banks.

## Match decision

REASSIGNED within candidates: assigned 840e4bb8 (29.6 m2, 5x6 m, point-in) is the east woodshed, far too small for the school; chosen f11ad51f (79.2 m2, 8.6x10.8 m, 4.1 m west) matches one-room school + entry vestibule, woodshed immediately east as described. Coordinator must update index GERS/version/anchor. footprint_problem none for reassigned footprint. Anchor = footprint ring vertex-mean (-94.97336637, 43.03953625), unverified;
never the NRHP locator point. **footprint_problem: none** (single
INDEX_SCHEMA vocabulary value).

## Stages

1. Massing/roof on footprint scale per evidence above.
2. Openings/features: regular windows/doors only, no irregular overlap.
3. Materials/refinement: bands/trim/chimney/dormers as evidenced; candidate.
4. Judge gate: HELD (see JUDGE.md).
5. Stage-5 fix (2026-12-31, held pending independent re-judge): side banks rebuilt as three regular white-framed 4/4 windows per side with separate shutters (solid panels, grey sash, brick accent no longer swallowing windows); plain entry door; smaller chimney cap. Footprint none unchanged.

## Palette / heights

Wall [0.93, 0.91, 0.86, 1], roof [0.38, 0.34, 0.3, 1], accent [0.42, 0.22, 0.16, 1], texture clapboard
(baseColorFactor written). Eave 3.6 m, total 6.4 m.

## Gaps

Vestibule/main split estimated from outline; shutter state regularised.

## Independent Re-Judge — stage 5

Independent re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held. Candidate verified identical to `rounds/stage-5.gltf` by SHA-256; `render.png` newer than candidate/stage-5 (fresh, stage-5 labelled), no rebuild needed. Evidence: README + NPS cache text/photos (cache-first, never Overpass). Scores: massing/roof 3.5, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.5; mean 3.10. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: none. publishable: false.

Render vs Section 7/photos: one-storey white clapboard gable school, south entry vestibule/stoop, north brick chimney with smaller cap, and three-window side bank all present on reassigned footprint (woodshed east). Deductions: side windows are tall dark slabs dominating the wall, not white-framed shuttered 4/4 banks; entry door shows fragmented pale shard; vestibule roof heavy. No regression in massing. Next fix: shrink/lighten sash, separate white frames and shutters, solid door.
