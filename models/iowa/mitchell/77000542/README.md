---
nrhp_ref: '77000542'
name: Mitchell County Courthouse
state: iowa
county: Mitchell
city: Osage
address: 500 State St.
gers_id: 4030ff90-4d1b-4b57-ae30-4e627acd1a43
status: held
held_reason: "Below bar (mean 3.00, fit 1.0): historic courthouse demolished; matched footprint is larger 2015 replacement (footprint_problem demolished). Stage-5 improved lantern/roof/windows; recommend leaveOffMap in index until placement policy decided."
footprint_problem: demolished
lon: -92.81395515
lat: 43.2826122875
eave_height_m: 9.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000542
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 1.0}
  footprint_fit: 1.0
  footprint_problem: demolished
  held_reason: "Below bar (mean 3.00, fit 1.0): historic courthouse demolished; matched footprint is larger 2015 replacement (footprint_problem demolished). Stage-5 improved lantern/roof/windows; recommend leaveOffMap in index until placement policy decided."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-17/18; agent e1ac48b1-f99a-41bf-b914-a53410eeee92"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.81395515
  lat: 43.2826122875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000001100000049ca2775133457c0a441c01028a445406d44e680133457c028a5564e31a44540a76730fc163457c02eaa454431a44540068772fd163457c099fedb1b32a4454059969e9f183457c0b140aa1732a44540c4d6c79e183457c03ae2355431a44540d5b4e622193457c01063885231a44540b856201f193457c0ca04b28d2ea44540b75384e5193457c0a185048c2ea445403ad67be0193457c049d6e1e82aa4454082fba655193457c073558fea2aa445409a3d7551193457c0e0a128d027a445404770c8ab183457c00921d6d127a44540e75086aa183457c0bc410f1027a445407d7555a0163457c0ce7eee1527a44540dd9497a1163457c0d4c55c0828a4454049ca2775133457c0a441c01028a44540
  bbox: [-92.8140806, 43.2824421, -92.8136876, 43.2827792]
publishable: false
---

# 77000542 - Mitchell County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, FOOTPRINTS embedded, anchor =
footprint ring vertex-mean). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate, verified byte-identical to a fresh
no-arg run). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination photos; stage package built
(`stages.html`, UNJUDGED). No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status:
**held, pending independent judge** (no scores claimed). Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost
(paced, no 429) into the shared Iowa nps-cache and read/viewed below.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: 1858-60 brick main block on stone basement, prostyle temple form, tetrastyle Doric portico north (fluted attenuated columns, circular plinths, bulky capitals, coupled-bracket frieze, full entablature/raking cornice, segmental attic window); distyle portico in-antis at door; 72 ft hallway; pilasters divide sides into 5 bays; 2/2 sash, triangular stone lintels, tall floor-length upper windows; square lantern above pediment in front of front wall, two Gothic-lancet bays per elevation, convex hipped roof; 1879/1882 two-bay two-storey hipped side wings; 1926 rear wing.
- Photos 1-2 viewed: from northeast and north face -- portico, lantern, east 5-bay side and side wing read as described.
- Demolition/replacement: web check 2026-12-31 -- former courthouse razed, new courthouse built 2015 on same location facing South Fifth St. (former faced State St.), mimicking brick/portico/cupola with side extensions, 30,000 sq ft.

## Match decision

Top candidate `4030ff90` (name 'Mitchell County Courthouse', point-in-footprint, score 115, 990 m2, 31.8x37.3 m) is the 2015 replacement, not the historic building. **footprintProblem: demolished.** Historic model (~14.6 m wide main block, 21.9 m/72 ft deep, wings to 27.2 m) rooted at footprint ring vertex-mean anchor (closing vertex excluded), unverified; coordinator/judge to decide map placement (leaveOffMap not set here).

## Stages

1. Massing: temple main block + gable/pediment roof, tetrastyle portico on stereobate, hipped east/west wings, rear wing, square lantern on drum with hipped cap.
2. Openings: front 3 bays + in-antis door, segmental attic window, 5-bay sides (tall upper/shorter lower), wing windows, lantern Gothic lancets, steps.
3. Materials/refinement: red brick, white trim/entablature, stone watertable, coupled brackets, side pilasters. Candidate = stage 3.

## Palette / heights

Red brick, white portico/trim/lantern, pale roof, dark glass. Eave 9.0 m, pediment ridge 11.8 m, lantern top 17.0 m, wings 9.4 m (72 ft depth + photo proportion).

## Gaps

- Main-block width and wing extents photo-estimated (only 72 ft hallway dimensioned).
- Placement on replacement footprint is nominal; historic siting/orientation vs 2015 building unverified.

## Re-Judge — stage 5, 2026-12-31 Iowa W3-17/18 (independent, did not sculpt)

Agent: e1ac48b1-f99a-41bf-b914-a53410eeee92. Scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 1.0; mean 3.00. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: demolished. publishable: false. Evidence: fresh render of rounds/stage-5.gltf (candidate md5-identical where present; render.png on disk is stale stage-3) vs NPS nomination Text/Photos evidence in README/JUDGE.md (cache-first; not-digitized refs on labelled substitute evidence). No sculpt/index/JUDGE edits; README only.

Fresh stage-5 render (candidate = stage-5): brick temple-form main block, tetrastyle portico columns, five-bay pilastered sides with tall upper windows now regular, hipped side wings, darker roof, and square lantern with two Gothic lancet bays per elevation and two-stage convex-profile cap now reads. Decisive bar failure unchanged: footprint fit 1.0, footprint_problem demolished — razed after 2013, GERS is the 2015 replacement; historic-scale model does not fill it and must not be presented as extant. Regression/detail: no statue/spire confusion. Recommend coordinator set leaveOffMap; ship only as labelled historic reconstruction.
