---
nrhp_ref: '83000397'
name: Emmetsburg Public Library
state: iowa
county: Palo Alto
city: Emmetsburg
address: 10th St. on Courthouse Sq.
gers_id: 9d1cbd60-e41c-4513-b7c2-50b88d130813
status: held
held_reason: "Stage-5 improvements verified: centre pavilion is taller/deeper with large arched recess and stepped stone buttresses, main windows are now tall rectangular sash engaging the stringcourse, and round gable window/unevidenced chimney are gone. Still held: pavilion reads as a brown gabled vestibule merging into the main tile roof rather than the photographed shaped-parapet pavilion, buttresses are oversized/pale, and brick walls and roof are too close in tone, flattening the Carnegie-library identity. East-front orientation and vestibule split inside the merged rectangle remain inferred/estimated."
footprint_problem: too-big
lon: -94.69841805
lat: 43.08870458
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000397.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000397.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000397
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.0, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "Centre entrance pavilion is understated: render has a low gabled vestibule with round window and token buttresses, while photo shows a taller projecting pavilion with large arched entrance recess, stepped stone corner buttresses/quoins and shaped parapet/gable. Tall windows render strongly arched; photographed windows are tall rectangular sash with stone lintels/stringcourse. Prominent chimney is not evident in photo."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.69841805
  lat: 43.08870458
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000c90f4bb9b1ac57c095db51f75c8b4540b6e0a018b4ac57c089a361e75c8b454009c8f209b4ac57c00e661360588b45401cf79caab1ac57c0af5dda70588b4540c90f4bb9b1ac57c095db51f75c8b4540
  bbox: [-94.6984922, 43.0886345, -94.6983439, 43.0887746]
publishable: false
---

# 83000397 - Emmetsburg Public Library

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

- Inventory (Section 7 equivalent): 1911-12 Carnegie library by A. T. Simmons; brick side-gable-end type with projecting entrance vestibule in centre of long side; stepped stone corner buttresses (quoin-like) on centre pavilion; stone stringcourse around entire building engaging window lintels; raised basement, tall main floor; front stoop altered 1970s; on courthouse square grouping with courthouse and jail, behind the courthouse.
- Photos 1-2 viewed: long front with centre vestibule, round gable window, arched entrance/steps, tall arched windows, gable end with three windows, tile roof. Secondary: Carnegie address 804 Monroe St, building extant, library relocated. Mapillary: no coverage within 250 m.

## Match decision

Top candidate `9d1cbd60` retained, not reassigned: 14.3 m from NRHP point, 181.0 m2 rectangle 12.1 m E-W x 15.5 m N-S; only other candidate `ce362df4` is 26.1 m north. Long axis N-S puts the long/front side facing east, converging with the 804 Monroe St address and the NRHP point east of the footprint; modelled front east, gable ends north+south. **footprintProblem: plain rectangle merges the projecting vestibule into the outline (no projection in polygon; main/vestibule split estimated); identity assumptive-nearest and unverified. Anchor unverified.**

## Stages

1. Massing: main block + side-gable roof (ridge N-S), projecting east vestibule with own gable, stepped stone buttresses, stoop.
2. Openings/features: arched entrance, round vestibule gable window, tall front/rear/gable-end windows, basement windows, steps.
3. Materials/refinement: stone basement, stringcourse at lintels, water table, eaves brackets; brick + tile-red roof. Candidate = stage 3, HELD.

## Palette / heights

Dark red brick, pale stone trim/basement, tile-red gable roof. Eave 5.8 m, ridge 9.0 m, vestibule gable 7.7 m (photo proportion).

## Gaps

- East-front orientation inferred from footprint axis + Monroe St address, not from a digitized site plan.
- Vestibule projection depth estimated inside the merged rectangle.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.00 (massing/roof 3.5, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: held. Largest discrepancy: Centre entrance pavilion is understated: render has a low gabled vestibule with round window and token buttresses, while photo shows a taller projecting pavilion with large arched entrance recess, stepped stone corner buttresses/quoins and shaped parapet/gable. Tall windows render strongly arched; photographed windows are tall rectangular sash with stone lintels/stringcourse. Prominent chimney is not evident in photo. Fixes: Raise/deepen vestibule pavilion, model arched recess/door and stepped stone buttresses, remove or evidence round gable window and chimney; change main windows to tall rectangular sash engaging stone stringcourse/lintels; verify east-front orientation and vestibule split inside merged rectangle. Regression/detail: Side-gable massing, raised basement and regular bay rhythm correct; no tower/spire invented. Silhouette detail error is pavilion height/parapet and arched-vs-rectangular openings. Full review in `JUDGE.md`.

## Stage 5 fix (held pending re-judge)

Centre entrance pavilion raised and deepened with shaped parapet/gable blocks, a large arched entrance recess/door, and larger stepped stone corner buttresses/quoins; main windows changed from strongly arched to tall rectangular sash engaging the stone stringcourse/lintels; round gable window and the unevidenced chimney removed (footprint_problem normalised merged -> too-big). East-front orientation remains inferred. Rebuilt `sculpt.py` (clean, no arguments) to `candidate.gltf`, saved as `rounds/stage-5.gltf`, and re-rendered `render.png`. Status remains **held** with the stage-3 judge scores above unchanged; this round addresses the judge's largest discrepancy and awaits independent re-judge (no new score claimed).

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.0, footprint fit 3.0); footprint_problem: too-big; status: held; publishable: false. Prior mean 3.00 (+0.20). Largest discrepancy: Stage-5 improvements verified: centre pavilion is taller/deeper with large arched recess and stepped stone buttresses, main windows are now tall rectangular sash engaging the stringcourse, and round gable window/unevidenced chimney are gone. Still held: pavilion reads as a brown gabled vestibule merging into the main tile roof rather than the photographed shaped-parapet pavilion, buttresses are oversized/pale, and brick walls and roof are too close in tone, flattening the Carnegie-library identity. East-front orientation and vestibule split inside the merged rectangle remain inferred/estimated. Fixes: Model shaped parapet/gable front distinct from roof plane, scale down buttresses to quoin-like stepping, separate brick vs tile-roof tones, strengthen stone lintels/stringcourse; verify orientation/split. Regression/detail: Side-gable massing, raised basement and regular rectangular bay rhythm correct; no tower/spire invented. Arched-vs-rectangular opening error corrected; remaining silhouette error is pavilion parapet. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
