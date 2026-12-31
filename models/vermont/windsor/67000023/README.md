---
nrhp_ref: '67000023'
name: Marsh, George Perkins, Boyhood Home
state: vermont
county: Windsor
city: Woodstock
address: 54 Elm St.
gers_id: 49eeed90-b8f7-4615-bb9d-c9d5711ca6ee
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Stage-5 fix verified:
  mansard full story with crown band and dormer rows, cross gables, bay windows, two-tier loggia, taller
  chimneys. Still held: mansard reads as a huge flat-topped block, Queen Anne gables/bays/loggias in photos
  are miniature against the merged mansion footprint, ornament absent.'
lon: -72.518217475
lat: 43.630138925
eave_height_m: 9.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/67000023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/67000023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/67000023
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Stage-5 fix verified:
    mansard full story with crown band and dormer rows, cross gables, bay windows, two-tier loggia, taller
    chimneys. Still held: mansard reads as a huge flat-topped block, Queen Anne gables/bays/loggias in
    photos are miniature against the merged mansion footprint, ornament absent.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3
  - 2
footprint_problem: merged mansion footprint; mansard modelled as hip + dormers, flagged
sculpt: sculpt.py
anchor:
  lon: -72.518217475
  lat: 43.630138925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005d9896a2262152c0910f7a36abd04540e9dbdd5e2d2152c096e01e95acd04540ad7b759f2d2152c0386e8cf8a9d04540d215116a2b2152c091e79f85a9d04540c66757c62b2152c0f34300cba5d045402c4da5fa292152c06a32e36da5d045409d7bb4dd292152c0ceddae97a6d045401c785a23272152c0f8a41309a6d045405d9896a2262152c0910f7a36abd04540
  bbox:
  - -72.5184096
  - 43.6300485
  - -72.5179831
  - 43.6302668
publishable: false
---

# 67000023 — Marsh, George Perkins, Boyhood Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Marsh boyhood home enlarged by Billings: 3.5 stories, c.78x129ft excl. porches, mansard roof added raising a full story, large southeast wing (Section 7).
- Queen Anne appearance: numerous gables, bay windows, offsets, broad porches with lattice/spindle ornament, upper loggias, tall ornamental brick chimneys.
- Original 50x40ft two-story five-bay house core inside; caretaker cottage separate. Photos viewed.

## Match decision

confident-ish (named, polygon-overlap, score 50.5, dist 124m is polygon centroid offset). Chosen 49eeed90-b8f7-4615-bb9d-c9d5711ca6ee score 50.5, dist 124.0m,
area 532.9m2, Overture height 14.2, name 'George Perkins Marsh Boyhood Home',
evidence ['polygon-overlap 1.00', "name-sim 0.82 'George Perkins Marsh Boyhood Home'"]. Anchor = footprint ring vertex-mean
(-72.518217475, 43.630138925), never the NRHP point [-72.51962648904156, 43.630933155288304].
Footprint problem: merged mansion footprint; mansard modelled as hip + dormers, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.6m/mansard top 13.4m from 3.5 stories; Overture height 14.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.10/5** (massing_roof 2, openings_bays 2.5, features 1.5, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Mansard roof (full added story) modelled as a plain hip, so the Billings Queen Anne silhouette in photos 1/3 is lost; numerous gables/bay windows/loggias collapse to slab porches and a corner turret, ornamental chimneys miniature, merged footprint.

Stage-5 changes, addressing that discrepancy first: mansard full story with crown band and dormer rows front/rear, cross gables, two bay windows, two-tier loggia porch with rails and columns, taller ornamental chimneys. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
