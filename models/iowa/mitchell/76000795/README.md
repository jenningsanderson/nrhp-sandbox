---
nrhp_ref: '76000795'
name: "First Lutheran Church"
state: iowa
county: Mitchell
city: St. Ansgar
address: "212 N. Main St."
gers_id: c4c40b86-560c-415f-a33f-8c248653f3b8
status: held
held_reason: "Model above bar on quality (mean 3.90) but footprint fit 2.5 <3: Overture rectangle 32.5x10.5 m longer than documented church+narthex+frame addition (footprint_problem too-big), held/publishable false until footprint redrawn."
footprint_problem: too-big
lon: -92.9257831
lat: 43.38008845
eave_height_m: 6.4
total_height_m: 28.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000795.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000795.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000795
  nomination_digitized: true
quality:
  verdict: HELD
  mean: 3.90
  scores: {massing_roof: 4.5, openings_bays: 4.0, features: 4.5, materials_color: 4.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "Model above bar on quality (mean 3.90) but footprint fit 2.5 <3: Overture rectangle 32.5x10.5 m longer than documented church+narthex+frame addition (footprint_problem too-big), held/publishable false until footprint redrawn."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-17/18; agent e1ac48b1-f99a-41bf-b914-a53410eeee92"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.9257831
  lat: 43.38008845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000ffcf61be3c3b57c02843554ca5b04540a5cc17c53c3b57c0b6c3ba4ca8b0454043082351433b57c03313b12da8b045409c0b6d4a433b57c0a6924b2da5b04540ffcf61be3c3b57c02843554ca5b04540
  bbox:
  - -92.9259837
  - 43.3800408
  - -92.9255825
  - 43.3801361
publishable: false
---

# 76000795 - First Lutheran Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

1868 vernacular Gothic Revival limestone church, cut limestone coursed rubble walls 2 ft thick, original approx. 36x60 ft (nave 36x45, chancel 15x25, 21 ft ceiling), 92 ft steeple at east end with 1868 bell, lancet side windows in recessed panels, Gothic-arch cornice motif repeated on spire; 1941 stone narthex 14x28 ft at east end; small pre-1875 one-story frame addition at back (west) with wide vertical white siding, brick foundation, gable roof. Photo viewed (east front, tall spire).

Footprint: Overture 2026-12-16.0 GERS `c4c40b86-560c-415f-a33f-8c248653f3b8` v4,
329.3 m2, match score 39.7, distance 0.3 m.
Anchor is the footprint ring vertex-mean (-92.9257831, 43.38008845),
embedded in `sculpt.py` as FOOTPRINTS + WKB. Nomination digitized at NPS
pdfhost: true.

## Stages

- Stage 1: footprint-rooted massing and roof forms as documented above.
- Stage 2: openings, doors, porch/tower/entrance features and bay rhythm.
- Stage 3: materials/colors, foundation/cornice/stringcourse bands,
  brackets/lintels/crosses and other refinement; candidate for judging.

## Status

**Held pending independent judge.** Held pending independent judge; Overture rectangle is 32.5x10.5 m / 329.3 m2, longer than documented church+narthex+frame addition, so footprint_problem too-big; model built to documented dimensions inside it. No quality scores are
claimed by the sculptor.

## Re-Judge — stage 5, 2026-12-31 Iowa W3-17/18 (independent, did not sculpt)

Agent: e1ac48b1-f99a-41bf-b914-a53410eeee92. Scores: massing/roof 4.5, openings/bays 4.0, features 4.5, materials/color 4.0, footprint fit 2.5; mean 3.90. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-big. publishable: false. Evidence: fresh render of rounds/stage-5.gltf (candidate md5-identical where present; render.png on disk is stale stage-3) vs NPS nomination Text/Photos evidence in README/JUDGE.md (cache-first; not-digitized refs on labelled substitute evidence). No sculpt/index/JUDGE edits; README only.

Fresh stage-5 render (candidate = stage-5): coursed limestone nave/chancel, recessed lancets now regular, 1941 stone narthex with Gothic entrance, tall east steeple with belfry lancets and spire+cross (correctly spire, not statue) all read strongly; proportions match 36x60 ft church / 92 ft steeple. Sole bar failure remains footprint fit 2.5, footprint_problem too-big — model built to documented dimensions inside an over-long rectangle. Regression/detail: none; Gothic cornice motif simplified. Fix is footprint redraw, not sculpting.
