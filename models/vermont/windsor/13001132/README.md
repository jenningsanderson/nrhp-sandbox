---
nrhp_ref: '13001132'
name: Blaisdell, Augustus and Laura, House
state: vermont
county: Windsor
city: Chester
address: 517 Depot St.
gers_id: 83ea3d13-1ad8-4010-a27a-78ed76fc8d5d
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Stage-5 fix verified:
  rear wing ridge lowered clear of the main junction, double-porch rails both levels, peaked caps, corner
  pilasters, rear wing windows; gable-front main block and blind round-arch window read. Still held: porch
  posts thin/generic, turned work not legible; mean below pass bar.'
lon: -72.59006695
lat: 43.26728321666667
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001132
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Stage-5 fix verified:
    rear wing ridge lowered clear of the main junction, double-porch rails both levels, peaked caps, corner
    pilasters, rear wing windows; gable-front main block and blind round-arch window read. Still held:
    porch posts thin/generic, turned work not legible; mean below pass bar.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 3
footprint_problem: footprint L-plan merges main+wing; porches modelled projecting, flagged
sculpt: sculpt.py
anchor:
  lon: -72.59006695
  lat: 43.26728321666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c54263dcc32552c0bac2161637a24540d0d03fc1c52552c0c748f60835a24540ef906280c42552c0bc02d19332a24540e508be0ec12552c0f065474f36a24540ae62f19bc22552c04e62105839a24540e3fc4d28c42552c0a23891aa37a24540c54263dcc32552c0bac2161637a24540
  bbox:
  - -72.590195
  - 43.2671685
  - -72.5899083
  - 43.267375
publishable: false
---

# 13001132 — Blaisdell, Augustus and Laura, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2.75-story wood-frame gable-front Greek Revival/Italianate house, 5x4-bay main block, slate roof, weatherboard (Section 7).
- Two-story 6x1-bay rear wing with open two-story shed-roof porch on turned posts along south elevation.
- Single-story flat-roof Italianate front porch on square columns, recessed central entry, blind round-arched gable window, paired central windows, peaked window caps. Photos in Text PDF.

## Match decision

confident (named, point-in-footprint, score 107.6). Chosen 83ea3d13-1ad8-4010-a27a-78ed76fc8d5d score 107.6, dist 0.0m,
area 244.1m2, Overture height 8.2, name 'Augustus and Laura Blaisdell House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.71 'Augustus and Laura Blaisdell House'"]. Anchor = footprint ring vertex-mean
(-72.59006695, 43.26728321666667), never the NRHP point [-72.59005448599999, 43.26727169700007].
Footprint problem: footprint L-plan merges main+wing; porches modelled projecting, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/ridge 10.8m from 2.75 stories; Overture height 8.2m under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.10/5** (massing_roof 3.5, openings_bays 3, features 2.5, materials_color 3.5, footprint_fit 3).
Largest discrepancy: Best of tranche: gable-front 5x4 main block, blind round-arch gable window, front porch and 2-story rear wing with double porch all read; but wing roof is an oversized hip swallowing the main roof junction, turned posts/peaked caps/pilasters not legible, rear elevations blank.

Stage-5 changes, addressing that discrepancy first: rear wing roof ridge lowered so it no longer swallows the main junction; turned-post capitals/bases, double-porch rails both levels, peaked window caps, corner pilasters and rear wing end windows. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
