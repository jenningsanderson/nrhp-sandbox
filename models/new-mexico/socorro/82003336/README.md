---
nrhp_ref: "82003336"
name: Main Street Commercial Building
state: new-mexico
county: socorro
city: Magdalena
address: Main St.
gers_id: c64064e1-cfb3-4d68-9a43-80894309cbf4
overture_version: 2
status: held
held_reason: "awaiting independent judge; Merged footprint portion approximate."
lon: -107.24407647
lat: 34.11766358
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003336
sculpt: sculpt.py
anchor:
  lon: -107.24407647
  lat: 34.11766358
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f8c610009ccf5ac063a8d4360f0f41400f62670a9dcf5ac05bd9f456130f4140ad7598e5a1cf5ac09945cdfc0f0f4140603aaddba0cf5ac00c55d6db0b0f4140f8c610009ccf5ac063a8d4360f0f4140
  bbox:
  - -107.2442564
  - 34.1175494
  - -107.2438965
  - 34.1177777
publishable: true
footprint_problem: "Merged footprint portion approximate."
quality:
  verdict: null
  score: null
  footprint_fit: null
  review_status: held awaiting independent judge (unjudged stage-3 candidate; no scores claimed)
---

# 82003336 — Main Street Commercial Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo view east viewed. East side Main between Bank and Depot, one-story flat roof adobe, front red brick sides stuccoed, rear porch/entry post-1930, front two bays, projecting piers corners/centre, doors at each end windows centre, segmental arches decorative brick panels above, undecorated cornice, darker red panel brickwork. Boundary approx 8x15m.

## Match decision

Top candidate 'Market Place' 447.6m2 shared merged footprint with Bank of Magdalena (82003328); modelled as northern smaller portion, shared GERS flagged. Score 36.5 dist3.5m.
Chosen GERS `c64064e1-cfb3-4d68-9a43-80894309cbf4` v2, area 447.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.24407647, 34.11766358), never the NRHP point (-107.24386498199999, 34.117636567000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.6×15.1 m frame (u at 22.5°, front W), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 4.4 m / total 5.2 m from nomination form and photo proportion.
Gaps/inference: Merged footprint portion approximate. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Front piers widened/deepened and raised, decorative panels projected further with a corbel row above each bay, side arches given trim hoods; shared portion unchanged.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Building rebuilt whole within its portion of the shared merged footprint: parapeted flat-roof block (panelized, no empty full-footprint parapet frame or floating arches), two-bay red-brick front on the Main St face with projecting corner/centre piers, doors at each end and segmental-arch windows at centre, decorative darker-red panels above each bay, undecorated cornice cap, stuccoed side windows and rear porch/entry. Remaining: portion width approximate within merged GERS as instructed (front narrower than the 8 m boundary), lettering none documented.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
