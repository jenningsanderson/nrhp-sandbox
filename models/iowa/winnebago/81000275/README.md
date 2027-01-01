---
nrhp_ref: '81000275'
name: Winnebago County Courthouse
state: iowa
county: Winnebago
city: Forest City
address: J St.
gers_id: b4a6e6c7-fccf-45d5-a33a-4b30747bbf79
status: held
held_reason: "Stage-5 central gabled pavilion with large arched window and enlarged three-arch arcade now read, and the plain 2002 SW addition is lower/less dominant. Still held: NE tower reads as a detached square block with a low pyramid cap and clock/belfry detail is not legible in render vs the photographed five-storey tower with clock faces below belfry arches; arcade placement/identity vs photo, sparse tall windows, and the estimated historic/addition split inside the merged outline dilute the Romanesque courthouse identity."
footprint_problem: too-big
lon: -93.63902108
lat: 43.26294142
eave_height_m: 11.0
total_height_m: 19.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000275
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "Historic identity is diluted: central gabled pavilion with large arched window in photo is absent (plain hip roof in render), NE clock tower reads detached with low wide pyramid cap, token clock discs and weak belfry arches, and three-arch entrance arcade is a small porch-like appendage. Plain 2002 SW addition is oversized/dominant in render and historic/addition split inside merged outline is estimated."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.63902108
  lat: 43.26294142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000611ff873e56857c07bc5ae48a7a145402cb64945e36857c0ce67e503a7a14540df49b0dde26857c065283806aea14540fa64202ae86857c0181527adaea14540e80d9cd8e86857c0adb717e2a2a1454037fc6ebae56857c03ce8c880a2a14540611ff873e56857c07bc5ae48a7a14540
  bbox: [-93.6392118, 43.2627717, -93.6388468, 43.2631432]
publishable: false
---

# 81000275 - Winnebago County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429)
and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed)

- Inventory (Section 7 equivalent): 1894-96 Kinney & Orth, Victorian Romanesque; brick and stone, raised coarse-stone basement, two tall floors, hipped roof; main entrance recessed within arcade of three round arches; tower roof lowered, aluminum sash/doors and glass brick added, interior remodelled.
- Photos 1-2 viewed: east front with three-arch arcade, NE clock tower, corner pavilions, stone banding, tall arched windows. Secondary check: faces east (126 S. Clark St), five-storey NE tower, pyramid roofs on projecting corner pavilions, 2002 addition on west/south side.

## Match decision

Top candidate `b4a6e6c7` accepted: point-in-footprint, score 90.0, 880.0 m2. **footprintProblem: polygon merges the historic block with the 2002 SW addition lobe; historic/addition split estimated, addition modelled plain/lower/flat-roofed and labelled as such, historic block dominant. Anchor unverified.**

## Stages

1. Massing: historic block + hip roof, NE five-storey clock tower with shortened pyramid roof, corner pavilions with pyramid roofs, east entrance arcade, plain 2002 SW addition.
2. Openings/features: three entrance arches/steps, tall arched windows all elevations, tower windows/belfry arches/clock discs, addition windows.
3. Materials/refinement: stone basement, stone banding, tower band/cornice, addition cornice; buff-red brick texture. Candidate = stage 3, HELD.

## Palette / heights

Buff-red brick, pale stone basement/banding, dark hip/pyramid roofs. Eave 11.0 m, ridge 14.4 m, tower 17.4 m + roof 19.8 m; addition 8.75 m (photo proportion).

## Gaps

- Historic/addition boundary inside merged outline estimated; addition fenestration regularised.
- Clock faces are blank discs; carved stone banding (incl. reported Winnebago head) not modelled.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.90 (massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: held. Largest discrepancy: Historic identity is diluted: central gabled pavilion with large arched window in photo is absent (plain hip roof in render), NE clock tower reads detached with low wide pyramid cap, token clock discs and weak belfry arches, and three-arch entrance arcade is a small porch-like appendage. Plain 2002 SW addition is oversized/dominant in render and historic/addition split inside merged outline is estimated. Fixes: Add central gabled pavilion + arched window, rebuild tower as integrated five-storey NE tower with belfry arches, clock faces and lowered-but-legible pyramid roof, enlarge three-arch recessed arcade/steps, strengthen stone banding/basement and tall arched windows; demote/shrink 2002 addition and verify split/orientation. Regression/detail: Brick/stone palette, hip roof and corner-pavilion pyramids are in the right family; windows regular but too sparse/small. Silhouette detail errors are missing central gable and tower cap/clock, not complexity without evidence. Full review in `JUDGE.md`.

## Stage 5 fix (held pending re-judge)

Central gabled pavilion added on the east front with a large arched window and gable arch above an enlarged three-arch recessed arcade/steps; NE tower given paired belfry arches and large clock faces below the belfry with a narrower, steeper lowered pyramid roof; stone pavilion band/cornice added; plain 2002 SW addition shrunk and lowered so the historic block dominates (footprint_problem normalised merged -> too-big; historic/addition split still estimated). Rebuilt `sculpt.py` (clean, no arguments) to `candidate.gltf`, saved as `rounds/stage-5.gltf`, and re-rendered `render.png`. Status remains **held** with the stage-3 judge scores above unchanged; this round addresses the judge's largest discrepancy and awaits independent re-judge (no new score claimed).

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: held; publishable: false. Prior mean 2.90 (+0.30). Largest discrepancy: Stage-5 central gabled pavilion with large arched window and enlarged three-arch arcade now read, and the plain 2002 SW addition is lower/less dominant. Still held: NE tower reads as a detached square block with a low pyramid cap and clock/belfry detail is not legible in render vs the photographed five-storey tower with clock faces below belfry arches; arcade placement/identity vs photo, sparse tall windows, and the estimated historic/addition split inside the merged outline dilute the Romanesque courthouse identity. Fixes: Integrate tower with main block, make clock faces and paired belfry arches legible at render scale, steepen/clarify lowered pyramid cap, densify tall arched windows and stone banding/basement; verify arcade position and historic/addition split, demote addition further if evidenced. Regression/detail: Brick/stone palette, hip roof, corner-pavilion pyramids and central gable retained; windows regular but sparse. Silhouette detail errors are tower cap/clock legibility, not complexity without evidence. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
