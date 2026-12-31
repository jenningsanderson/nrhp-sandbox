---
nrhp_ref: '13000374'
name: Beaver Meadow School
state: vermont
county: Windsor
city: Norwich
address: 246 Chapel Hill Rd.
gers_id: 3200df7c-910e-4d73-bfda-4b5cb4837356
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Stage-5 fix verified:
  belfry rebuilt as clapboarded base, open arched section and low hipped cap; exterior chimney centred
  on rear gable flanked by large rear windows; shed addition roofed. Still held: windows are plain dark
  units, shed/main junction crude; mean below pass bar.'
lon: -72.3715499
lat: 43.76457775714285
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000374
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Stage-5 fix verified:
    belfry rebuilt as clapboarded base, open arched section and low hipped cap; exterior chimney centred
    on rear gable flanked by large rear windows; shed addition roofed. Still held: windows are plain dark
    units, shed/main junction crude; mean below pass bar.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 3.5
footprint_problem: 'none major: L-plan footprint matches main+shed'
sculpt: sculpt.py
anchor:
  lon: -72.3715499
  lat: 43.76457775714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000ca52ebfdc61752c0998fb5d0dfe1454046e460dbc71752c0bd93aa48e0e14540047c6decc81752c0d79f692edce1454034d593f9c71752c09021b6aadbe1454011305f03c71752c01f245525dbe14540faf02c41c61752c08e2feb0fdee1454070abc54cc71752c0b866e1a1dee14540ca52ebfdc61752c0998fb5d0dfe14540
  bbox:
  - -72.3716384
  - 43.7645003
  - -72.3714755
  - 43.7646571
publishable: false
---

# 13000374 — Beaver Meadow School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Colonial Revival school, 3x5-bay gable-front main block, one-story shed addition across west side + smaller rear shed, stone/concrete foundations (Section 7).
- Wood belfry: square clapboarded base, open section, low hipped asphalt roof; plain trim/frieze, metal roof, weatherboard.
- Rear elevation two large 6/6 school windows flanking central exterior brick chimney bisecting gable peak. Photos in Text PDF viewed.

## Match decision

confident (named, 3.3m, score 61.7). Chosen 3200df7c-910e-4d73-bfda-4b5cb4837356 score 61.7, dist 3.3m,
area 125.5m2, Overture height 6.7, name 'Beaver Meadow School',
evidence ['dist 3.3m', "name-sim 1.00 'Beaver Meadow School'"]. Anchor = footprint ring vertex-mean
(-72.3715499, 43.76457775714285), never the NRHP point [-72.37146046099997, 43.76453277300004].
Footprint problem: none major: L-plan footprint matches main+shed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.6m/ridge 6.4m, belfry 8.8m; Overture height 6.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 3.5).
Largest discrepancy: Belfry is a solid block with hip cap, no open section; rear pair of large 6/6 windows flanking exterior chimney not legible (chimney at gable corner), shed addition roof/walls merge into main block, windows brown. Gable-front 3x5 massing correct.

Stage-5 changes, addressing that discrepancy first: belfry rebuilt as clapboarded base, open arched section and low hipped cap; exterior chimney centred on rear gable flanked by large rear windows; shed addition given a sloped shed roof and eave band. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
