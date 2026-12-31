---
nrhp_ref: '100005565'
name: Grundy Center High School
state: iowa
county: Grundy
city: Grundy Center
address: 1001 8th St.
gers_id: e54d7de4-6e26-4c51-b641-4a4636f07cca
status: held
held_reason: "Substitute evidence only (nomination not digitized): brick now renders and entrances/piers read, but pier/trim articulation is still weak; coarse L outline, gymnasium/wing split and east-leg facade orientation inferred."
footprint_problem: unsure-match
lon: -92.77445192
lat: 42.3583644
eave_height_m: 8.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005565
  nomination_digitized: false
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: unsure-match
  held_reason: "Substitute evidence only (nomination not digitized): brick now renders and entrances/piers read, but pier/trim articulation is still weak; coarse L outline, gymnasium/wing split and east-leg facade orientation inferred."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.77445192
  lat: 42.3583644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000070000005f984c158c3157c05518b6c1e42d4540961c1c91943157c03e7ac37de42d45404307b87b943157c01da21babde2d454086d4a35f913157c08e1546c4de2d4540c87e164b913157c00259993ad92d4540188dc6eb8b3157c0a9836165d92d45405f984c158c3157c05518b6c1e42d4540
  bbox:
  - -92.7746928
  - 42.3581918
  - -92.7741651
  - 42.3585436
publishable: false
---

# 100005565 - Grundy Center High School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

Nomination Text/Photos NOT digitized at NPS pdfhost (placeholder PNG returned 2026-12-31). Substitute evidence: NPS listing data (Education; Romanesque/Other; Seeley Son & Co., Kramer & Zoll), local school history (1916 building, gymnasium), and a vintage postcard photograph viewed (two-story brick, flat roof/parapet, brick-pier bays of tall windows, raised basement, three double-door entrances with steps, stone trim). Match: candidate e54d7de4 education/school, 1348.7 m2 L-plan 13.2 m from NRHP point = identity accepted. East leg modelled as principal facade to 8th St.; west wing is the north half only, per outline. footprintProblem: L outline is coarse (7 vertices); gymnasium/wing split and facade orientation inferred, not nomination-verified.

Footprint: Overture 2026-12-16.0 GERS `e54d7de4-6e26-4c51-b641-4a4636f07cca` v2,
1348.7 m2. Anchor is the footprint ring vertex-mean
(-92.77445192, 42.3583644), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination digitized at NPS pdfhost: false
(placeholder PNG returned; substitute sources used and labelled above; Mapillary panorama search returned no coverage at this site).

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.00 (massing/roof 3.5, openings/bays 3.5, features 2.5, materials/color 2.5, footprint fit 3.0); footprint_problem: unsure-match; status: held. Largest discrepancy: Substitute evidence only (nomination not digitized): walls render pale tan vs postcard two-storey brick; stone trim/brick-pier bays weak. Coarse 7-vertex L outline, gymnasium/wing split and east-leg facade orientation inferred, not nomination-verified. Fixes: Darken to brick with stone trim, articulate brick piers and three stepped entrances; obtain nomination/photos or imagery to verify facade orientation and gym wing. Regression/detail: Tall-window bays regular; flat parapet silhouette matches postcard, no invented tower/dormers. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Darkened walls to brick (WALL 0.42/0.20/0.14) and now write wall baseColorFactor (stage>=3) so brick actually renders instead of default pale tan; articulated east brick piers between bays, stone raised basement/trim, three stepped entrances (centre + flanking doors replacing ground windows there). Regression: tall-window bays regular; facade/gym orientation still inferred from substitute evidence. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.30 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem: unsure-match; status: held; publishable: false. Prior mean 3.00 (+0.30). Largest discrepancy: Substitute evidence only (nomination not digitized): brick now renders and entrances/piers read, but pier/trim articulation is still weak; coarse L outline, gymnasium/wing split and east-leg facade orientation inferred. Fixes: Obtain nomination/photos or imagery to verify facade orientation and gym wing; strengthen brick piers/stone trim. Regression/detail: Improved features/materials (+0.5/+1.0, brick factor now written); tall-window bays regular, flat parapet silhouette correct, no regression. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
