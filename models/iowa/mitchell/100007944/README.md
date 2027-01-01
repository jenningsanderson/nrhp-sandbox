---
nrhp_ref: '100007944'
name: "Our Savior's Lutheran Church"
state: iowa
county: Mitchell
city: Osage
address: "833 Ash St."
gers_id: ce8b946a-71f6-415f-9c24-aff8ba352952
status: held
held_reason: "Below bar (mean 2.90, fit 2.0): stage-5 regularised sparse windows, but nomination not digitized and 1,974.7 m2 outline merges sanctuary, wings and dominating east addition (footprint_problem too-big)."
footprint_problem: too-big
lon: -92.80839955
lat: 43.288528371875
eave_height_m: 7.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007944
  nomination_digitized: false
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "Below bar (mean 2.90, fit 2.0): stage-5 regularised sparse windows, but nomination not digitized and 1,974.7 m2 outline merges sanctuary, wings and dominating east addition (footprint_problem too-big)."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-17/18; agent e1ac48b1-f99a-41bf-b914-a53410eeee92"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.80839955
  lat: 43.288528371875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000210000004e4ea37fb83357c046ae4099eba44540540e773fb83357c001b8fe02e6a44540929158f7b43357c03dd0af52e6a44540f73fc05ab53357c032c115f5eea445407f7fefdbb53357c07a8780e8eea445402cddb820b63357c0acca19e5f4a445403668f9cbb83357c0e82a82a4f4a445407e2e64bfb83357c04ef62a8df3a445407297b32db93357c0a889e365f2a44540a19119b9b83357c0b4379d09f2a44540cbe2b496b83357c092f76008efa445409b9dfb61ba3357c0560dc2dceea445405f0f817eba3357c0ded0ef56f1a4454000ab2347ba3357c0c6466aebf1a44540e8d8e66bbb3357c03cd3f0d2f2a4454073eb7fcac23357c03ded951ef2a4454001bd70e7c23357c0536baba3f4a4454096760f75c43357c02abeeb7df4a445403c009821c43357c0e09ae040eda44540f0c4ac17c33357c08783296feca4454013affc43c43357c0c311a452eca44540ae5cb928c43357c0293fa9f6e9a445403d79fdeec23357c01730dc14eaa44540a2cb400ac33357c01c430070eca445405c3f5821c03357c087df4db7eca44540f71a272ac03357c0fe3dc27aeda445402d90453fbf3357c0b0726891eda445403fb61b33bf3357c07b794b83eca4454040a54a94bd3357c0cea5b8aaeca445405eec0786bd3357c00bc4a16deba44540b383a515ba3357c02e9a84c1eba44540e98596d0b83357c0469ad3c0eaa445404e4ea37fb83357c046ae4099eba44540
  bbox:
  - -92.8088658
  - 43.2882694
  - -92.8079203
  - 43.2887236
publishable: false
---

# 100007944 - Our Savior's Lutheran Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

NPS Text/Photos PDFs not digitized at pdfhost (placeholder image returned 2026-12-31); substitute evidence labelled: Mitchell County history - present limestone church on Ash St, groundbreaking 1951, first service 1955, builder/stonecutter E.B. Christoffersen, large walnut cross in front, matching-limestone bell tower erected 1984. Sanctuary modelled as steep-gabled limestone nave with south entrance projection and front cross, bell tower at southeast of nave, lower parish/education wings and the large east addition inside the merged outline. Fenestration inferred, not from nomination photos.

Footprint: Overture 2026-12-16.0 GERS `ce8b946a-71f6-415f-9c24-aff8ba352952` v4,
1974.7 m2, match score 120.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-92.80839955, 43.288528371875),
embedded in `sculpt.py` as FOOTPRINTS + WKB. Nomination digitized at NPS
pdfhost: false (placeholder image returned; substitute evidence above, labelled).

## Stages

- Stage 1: footprint-rooted massing and roof forms as documented above.
- Stage 2: openings, doors, porch/tower/entrance features and bay rhythm.
- Stage 3: materials/colors, foundation/cornice/stringcourse bands,
  brackets/lintels/crosses and other refinement; candidate for judging.

## Status

**Held pending independent judge.** Held pending independent judge; nomination not digitized and Overture outline (1,974.7 m2, 76x50 m) merges sanctuary, wings and east addition, so footprint_problem too-big. No quality scores are
claimed by the sculptor.

## Re-Judge — stage 5, 2026-12-31 Iowa W3-17/18 (independent, did not sculpt)

Agent: e1ac48b1-f99a-41bf-b914-a53410eeee92. Scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.0; mean 2.90. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-big. publishable: false. Evidence: fresh render of rounds/stage-5.gltf (candidate md5-identical where present; render.png on disk is stale stage-3) vs NPS nomination Text/Photos evidence in README/JUDGE.md (cache-first; not-digitized refs on labelled substitute evidence). No sculpt/index/JUDGE edits; README only.

Fresh stage-5 render (candidate = stage-5): steep-gabled limestone nave, front walnut cross, boxy bell tower and lower wings present, windows now small regular rectangles. But the large east addition inside the merged 76x50 m outline still dominates, tower reads as plain stone block, fenestration is inferred (nomination not digitized), footprint fit 2.0, footprint_problem too-big. Regression/detail: cross correctly a cross; scale hierarchy still wrong. Fix: obtain nomination/photos, separate historic sanctuary from addition, strengthen tower.
