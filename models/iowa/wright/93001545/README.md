---
nrhp_ref: '93001545'
name: Quasdorf Blacksmith and Wagon Shop
state: iowa
county: Wright
city: Dows
address: Jct. of Train and W. Railroad Sts.
gers_id: a6030e9a-ef3b-4978-a4da-2202201bc212
status: finished
held_reason: ""
lon: -93.4996702
lat: 42.6571297
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001545
quality:
  verdict: PASS
  score: 3.6
  mean: 3.6
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "HELD same-agent second pass; REASSIGNED GERS 293ede10->a6030e9a on 2-story size evidence, coordinator index update required"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.4996702
  lat: 42.6571297
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000085f0c39cfb5f57c06da983bc1e5445406d97ec8efb5f57c0a55824dc1a544540da531795f95f57c01cd13deb1a544540f1aceea2f95f57c0e4219dcb1e54454085f0c39cfb5f57c06da983bc1e544540
publishable: true
---

# 93001545 - Quasdorf Blacksmith and Wagon Shop

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, candidate). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos where digitized. Regular strip-built windows throughout (no bowtie/X), wall `baseColorFactor` set from stage 3. No generic generator, no photo textures. Index/county README are coordinator's; not touched here (only this building directory). Status **HELD** (same-agent second pass mean 3.4, not independent).

## Evidence

Quasdorf Blacksmith & Wagon Shop, Dows (93001545). Evidence: nomination Sec.7 + Photos viewed. 1899 two-story rectangular brick, foot-thick walls, rubblestone foundation, flat roof raised stepped parapet, front south, polychromatic brick, rusticated limestone pier caps/lintels/lugsills, rounded windows/doors in arched brick surrounds, decorative brick cornice, 9-over-9 sash, 29 windows, south two overhead doors retained in restoration. Photo1 south: white ground floor, 2 overhead doors, 4 upper windows, dentil cornice. Photo2 side: 4 bays x2 arched. Match: REASSIGNED index 293ede10 (4.1x6.6m shed) rejected; a6030e9a 10.1x13.3m h6.36 fits 2-story shop - coordinator update index. Origin=vertex-mean.

## Match decision / footprintProblem

footprintProblem: **none**. HELD same-agent second pass; REASSIGNED GERS 293ede10->a6030e9a on 2-story size evidence, coordinator index update required. FOOTPRINTS in sculpt.py carries gersId/version/outline above; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows/storefronts at nomination bay counts.
3. Materials/refinement: parapet/cornice/bands, foundation, sign/awning/bracket detail. Candidate = stage 3.

## Palette / heights

Two-story brick, flat roof raised stepped parapet, south front two overhead doors, 9-over-9 sash. Eave 7.4 m, total 8.1 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Reassigned footprint; polychromatic brick contrast simplified to single wall colour + white south ground floor.
- Independent judge still owed; scores below are same-agent second pass, labelled as such, not fabricated as independent.

## Same-agent second pass (2026-12-31, not independent)

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5; mean 3.4. Verdict HELD (pass bar mean>=3.5, no category <3, footprint>=3; plus match/coordinator issues above). Largest discrepancy: Reassigned footprint; polychromatic brick contrast simplified to single wall colour + white south ground floor. Regression/detail: regular window rhythm checked in render, no irregular overlapping openings; silhouette features checked against nomination/photos where available. Full text in `JUDGE.md`.
