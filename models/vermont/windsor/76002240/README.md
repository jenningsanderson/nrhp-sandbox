---
nrhp_ref: '76002240'
name: Bridgewater Woolen Mill
state: vermont
county: Windsor
city: Bridgewater
address: U.S.4
gers_id: 22232690-9588-4153-a7bd-3c938b23dcce
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified:
  massive square two-stage louvered cupola with hip roof/cresting/mast, Building B skinned in brick, framed
  double loading bays on three floors. Still held: Building B is a blank brick block, other mill buildings
  omitted/simplified, merged complex footprint.'
lon: -72.62071581666667
lat: 43.58692213333333
eave_height_m: 10.4
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76002240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76002240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76002240
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified:
    massive square two-stage louvered cupola with hip roof/cresting/mast, Building B skinned in brick,
    framed double loading bays on three floors. Still held: Building B is a blank brick block, other mill
    buildings omitted/simplified, merged complex footprint.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2
footprint_problem: assumptive-flagged merged complex; A+B modelled inside footprint, other wings simplified,
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.62071581666667
  lat: 43.58692213333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002b1c9ce3b72752c0aa9f92ce1bcb4540912c6002b72752c0ca9f145223cb4540e2d92fe9b92752c0b85cfdd824cb45409a249694bb2752c0ba5400e720cb4540b26900caba2752c09137afa01fcb45404d593cabbb2752c0d3bce3141dcb45402b1c9ce3b72752c0aa9f92ce1bcb4540
  bbox:
  - -72.6208294
  - 43.5867861
  - -72.620545
  - 43.587062
publishable: false
---

# 76002240 — Bridgewater Woolen Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Mill complex: four 3/3.5-story wood-frame clapboard buildings, 6/6 sash in pairs; Building A 3.5 stories, c.41x76ft, gable roof parallel street (Section 7).
- Massive square louvered cupola on two-stage base, hip roof metal cresting + weathervane; south gable double-door loading bays floors 2-3.
- Building B only brick structure, two stories c.30x55ft parallel A; one-story buildings south/east. Photos viewed.

## Match decision

weak reassigned: 22232690 'Ramuntos' (481m2, h13.3) is merged mill complex; top 174m2 candidate is annex/B, rejected as principal. Chosen 22232690-9588-4153-a7bd-3c938b23dcce score 22.7, dist 17.3m,
area 481.7m2, Overture height 13.3, name 'Ramuntos',
evidence ['dist 17.3m']. Anchor = footprint ring vertex-mean
(-72.62071581666667, 43.58692213333333), never the NRHP point [-72.62054370399994, 43.58718052000006].
Footprint problem: assumptive-flagged merged complex; A+B modelled inside footprint, other wings simplified, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.4m/ridge 13.8m, cupola 17.8m; Overture height 13.3m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.20/5** (massing_roof 2.5, openings_bays 2.5, features 1.5, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Massive square louvered cupola on two-stage base becomes a tiny shed-roof box; brick Building B modelled as small white clapboard wing, other mill buildings omitted/simplified, loading-bay doors garbled, windows brown.

Stage-5 changes, addressing that discrepancy first: massive square two-stage louvered cupola with hip roof, cresting and weathervane mast; Building B skinned in brick with dark sash; framed double loading bays on three floors. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
