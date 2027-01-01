---
nrhp_ref: '100011921'
name: Tastee-Freez Drive In and Dairy Store
state: iowa
county: Adair
city: Greenfield
address: 610 SE Kent Street
gers_id: 3ee979b3-096b-4a39-8d4e-455b6d35686c
status: held
held_reason: "HELD independent re-judge stage-5 mean 2.7: NPS nomination absent from cache/not digitized, form/sign/canopy inferred, match unsure-match; broad storefront not legible in render (sparse windows visible)"
lon: -94.4522727
lat: 41.3028436
eave_height_m: 3.5
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011921.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011921.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011921
quality:
  verdict: HELD
  score: 2.7
  mean: 2.7
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 2.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: "HELD independent re-judge stage-5 mean 2.7: NPS nomination absent from cache/not digitized, form/sign/canopy inferred, match unsure-match; broad storefront not legible in render (sparse windows visible)"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.4522727
  lat: 41.3028436
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000ccf2d0d2f09c57c0e283e85ac5a64440ef63bb31f39c57c0d7790a6fc5a6444007bd923ff39c57c0a94995cdc1a64440e44ba8e0f09c57c0b55373b9c1a64440ccf2d0d2f09c57c0e283e85ac5a64440
publishable: false
---

# 100011921 - Tastee-Freez Drive In and Dairy Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, candidate). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos where digitized. Regular strip-built windows throughout (no bowtie/X), wall `baseColorFactor` set from stage 3. No generic generator, no photo textures. Index/county README are coordinator's; not touched here (only this building directory). Status **HELD** (same-agent second pass mean 2.7, not independent).

## Evidence

Tastee-Freez Drive In and Dairy Store, Greenfield (100011921). Evidence: NPS Text/Photos NOT digitized (npgallery returns placeholder, paced fetch 2026-12-31); listed 2025-06-16, opened 1961 as Tastee-Freez, now Tiger Drive-In, appearance largely unchanged, only known Iowa larger-store design with kitchen, neon sign (published accounts). Footprint 12.4x12.5m h3.54 one-story square. Model: flat-roof drive-in, broad regular glass storefront north/west, service windows, sign band + pylon, canopy - labelled inferred where nomination unavailable. Match assumptive 18.8m from NRHP point: unsure-match. Origin=vertex-mean.

## Match decision / footprintProblem

footprintProblem: **unsure-match**. HELD same-agent second pass; NPS nomination not digitized in npgallery, form from footprint+published accounts, identity unsure-match. FOOTPRINTS in sculpt.py carries gersId/version/outline above; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows/storefronts at nomination bay counts.
3. Materials/refinement: parapet/cornice/bands, foundation, sign/awning/bracket detail. Candidate = stage 3.

## Palette / heights

1961 larger-store Tastee-Freez, one story flat roof, broad glass storefront, sign band/pylon, canopy. Eave 3.5 m, total 5.4 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Nomination not digitized in npgallery (paced fetch returned placeholder); storefront/sign/canopy inferred from larger-store Tastee-Freez type + published accounts, not nomination photos.
- Independent judge still owed; scores below are same-agent second pass, labelled as such, not fabricated as independent.

## Same-agent second pass (2026-12-31, not independent)

Scores massing 3.0, openings 2.5, features 2.5, materials 3.0, footprint fit 2.5; mean 2.7. Verdict HELD (pass bar mean>=3.5, no category <3, footprint>=3; plus match/coordinator issues above). Largest discrepancy: Nomination not digitized in npgallery (paced fetch returned placeholder); storefront/sign/canopy inferred from larger-store Tastee-Freez type + published accounts, not nomination photos. Regression/detail: regular window rhythm checked in render, no irregular overlapping openings; silhouette features checked against nomination/photos where available. Full text in `JUDGE.md`.

## Stage 5 fix (2026-12-31, held pending re-judge)

Candidate = `rounds/stage-5.gltf` (= `candidate.gltf`, no-arg `sculpt.py`). Broad near-full-width glass storefront north/west with thin piers, bulkheads and service counters replaces sparse windows; red-edged canopies; larger sign pylon/panel with letter ticks. Form remains labelled inferred (nomination not digitized/not in NPS cache); match still unsure-match. Status remains **held**, publishable false, pending independent re-judge of stage 5; stage-3 judge scores above are unchanged/not re-scored.
