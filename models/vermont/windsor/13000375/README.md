---
nrhp_ref: '13000375'
name: Root School
state: vermont
county: Windsor
city: Norwich
address: 987 Union Village Rd.
gers_id: e304c033-f567-436a-8391-35e459f8f5a1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Stage-5 fix verified:
  entry porch with full pediment, entablature, battered Tuscan columns, concrete step walls/steps, bulkhead
  added; hipped pyramidal roof and footprint size correct. Still held: roof oversized vs walls, windows
  plain 4-pane; mean below pass bar.'
lon: -72.27703547499999
lat: 43.75622835
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000375
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Stage-5 fix verified:
    entry porch with full pediment, entablature, battered Tuscan columns, concrete step walls/steps, bulkhead
    added; hipped pyramidal roof and footprint size correct. Still held: roof oversized vs walls, windows
    plain 4-pane; mean below pass bar.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 4
footprint_problem: none major
sculpt: sculpt.py
anchor:
  lon: -72.27703547499999
  lat: 43.75622835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000041b1ba7aba1152c085d21742cee04540820d3e83bc1152c0978bf84ecce045401d797b6bbb1152c057bc47ecc9e0454012bd8c62b91152c0440367dfcbe0454041b1ba7aba1152c085d21742cee04540
  bbox:
  - -72.2771309
  - 43.7561622
  - -72.27694
  - 43.7562945
publishable: false
---

# 13000375 — Root School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- One-story hipped pyramidal asphalt-roof frame Colonial Revival school, 32x38ft (Section 7).
- Classically detailed 5x8ft entry porch: gable roof, full pediment, entablature on battered square Tuscan columns, concrete step walls.
- Brick chimney front roof slope, bulkhead cellar entrance west of front facade. Photos in Text PDF viewed.

## Match decision

confident (point-in-footprint, score 90); footprint 12x9.6m matches 38x32ft. Chosen e304c033-f567-436a-8391-35e459f8f5a1 score 90.0, dist 0.0m,
area 116.5m2, Overture height 8.1, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.27703547499999, 43.75622835), never the NRHP point [-72.27705117999994, 43.75617284200007].
Footprint problem: none major.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.8m/hip top 7.0m; Overture height 8.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.5, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 4).
Largest discrepancy: Hipped pyramidal roof and footprint size correct, but classical entry porch becomes a hip-roof slab on thin sticks with no pediment/entablature/battered Tuscan columns/step walls; windows brown 4-pane, bulkhead absent.

Stage-5 changes, addressing that discrepancy first: entry porch given full pediment, entablature, battered Tuscan columns with bases/capitals, concrete step walls and steps; bulkhead cellar entrance added west of front. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
