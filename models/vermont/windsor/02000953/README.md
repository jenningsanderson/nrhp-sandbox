---
nrhp_ref: 02000953
name: Fessenden, Joseph, House
state: vermont
county: Windsor
city: Royalton
address: 58 Bridge St.
gers_id: aad634a8-5224-4a5c-a85d-222860ce53ba
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified:
  front/rear un-swapped, pedimented Tuscan door with transom on the 5-bay front, lintels both floors,
  columned rear porch retained. Still held: roof remains too steep/tall with oversized gable triangles
  vs the slate gable in photos, chimneys are small/pale not large brick ridge stacks, rear porch is a
  slab on thin sticks.'
lon: -72.546685325
lat: 43.8152494
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000953.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000953.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000953
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix verified:
    front/rear un-swapped, pedimented Tuscan door with transom on the 5-bay front, lintels both floors,
    columned rear porch retained. Still held: roof remains too steep/tall with oversized gable triangles
    vs the slate gable in photos, chimneys are small/pale not large brick ridge stacks, rear porch is
    a slab on thin sticks.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 2.5
  - 3.5
footprint_problem: 'none major: 16.6x15.2m footprint is main block; rear porch modelled projecting, flagged'
sculpt: sculpt.py
anchor:
  lon: -72.546685325
  lat: 43.8152494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009d46ff70fc2252c0b2ac45555de8454060f4cb16ff2252c0d113e0055be8454049731a58fd2252c0b66801da56e84540bb65e2b1fa2252c09701672959e845409d46ff70fc2252c0b2ac45555de84540
  bbox:
  - -72.5468194
  - 43.8151505
  - -72.5465512
  - 43.8153483
publishable: false
---

# 02000953 — Fessenden, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Georgian/Federal house built into hillside, 2.5 stories front / 3.5 rear, symmetrical five-bay front under eave side of slate gable roof, clapboard (Section 7).
- Two large brick ridge chimneys, 12/12 sash, elaborate lintels, Tuscan door surround with pediment + semicircular transom; gable facades four bays + attic pair.
- Rear shed-roof porch on Tuscan columns, centered gable dormer rear slope; moved barns non-contributing, not modelled. Photos viewed.

## Match decision

confident (named footprint, 1.7m, score 55.3). Chosen aad634a8-5224-4a5c-a85d-222860ce53ba score 55.3, dist 1.7m,
area 251.1m2, Overture height 10.6, name 'Joseph Fessenden House',
evidence ['dist 1.7m', "name-sim 0.68 'Joseph Fessenden House'"]. Anchor = footprint ring vertex-mean
(-72.546685325, 43.8152494), never the NRHP point [-72.54679066799997, 43.81521306500008].
Footprint problem: none major: 16.6x15.2m footprint is main block; rear porch modelled projecting, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.8m from 2.5 stories; Overture height 10.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 3.5).
Largest discrepancy: Front/rear appear swapped: the 5-bay front elevation (photo 3) has a central window and no Tuscan pedimented door, while door+full-width columned porch sit on the opposite face; roof too steep/tall for the slate gable, lintels/transom absent, sash brown. Twin ridge chimneys and massing good.

Stage-5 changes, addressing that discrepancy first: front/rear un-swapped: Tuscan pilastered, pedimented door with semicircular transom on the 5-bay front, columned porch retained as rear porch, front lintels both floors, slate roof ridge lowered. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
