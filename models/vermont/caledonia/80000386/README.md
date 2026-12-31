---
nrhp_ref: '80000386'
name: Darling Inn
state: vermont
county: Caledonia
city: Lyndonville
address: Depot St.
gers_id: 9dda093c-a920-4c25-b5f6-b254a8116cb2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick wall texture,
  enlarged dormers, relieved pavilions and the columned 5-bay Tuscan porch with entablature now read and
  fix part of the stage-3 plain-block discrepancy; still held because the principal and rear elevations
  go blank over roughly the right half (photo shows regular sash across the full facade), the U-plan rear
  court still does not read in the rectangular mass, and patera/fanlight detail is barely visible.
lon: -72.0039687
lat: 44.5343265
eave_height_m: 11.2
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000386
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick wall texture,
    enlarged dormers, relieved pavilions and the columned 5-bay Tuscan porch with entablature now read
    and fix part of the stage-3 plain-block discrepancy; still held because the principal and rear elevations
    go blank over roughly the right half (photo shows regular sash across the full facade), the U-plan
    rear court still does not read in the rectangular mass, and patera/fanlight detail is barely visible.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: footprint is plain rectangle; U-plan rear court and pavilion relief simplified, porch
  modelled as projection
sculpt: sculpt.py
anchor:
  lon: -72.0039687
  lat: 44.5343265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e6b56d733e0052c0ec14ab0661444640528605523d0052c0e4bb94ba64444640aea47098430052c0eecd6f986844464042d4d8b9440052c0f62686e464444640e6b56d733e0052c0ec14ab0661444640
  bbox:
  - -72.0041947
  - 44.534211
  - -72.0037427
  - 44.534442
publishable: false
---

# 80000386 — Darling Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Brick gable-roofed 3.5-story Federal Revival former hotel, U-shaped symmetrical plan, main block 115.5ft overall, end pavilions 35ft wide/3 bays relieved 2ft, centre 5 bays with projecting entrance (nomination description).
- North elevation 1-story 5-bay entry porch: paired Tuscan columns, full entablature with patera frieze, pedimented centre pavilion; full-height round-headed windows under porch, glazed double doors with fanlight.
- Poured-concrete foundation/water table. Photos show brick facade, porch and pavilions.

## Match decision

reassigned by size: chosen 9dda093c 33.2m wide matches documented 115.5ft (35.2m); nearer 03437bb8 (25.3m) too small. Both c.10.5m from point. Chosen 9dda093c-a920-4c25-b5f6-b254a8116cb2 score 29.2, dist 10.8m,
area 454.4m2, Overture height 6.6, name None,
evidence ['dist 10.8m']. Anchor = footprint ring vertex-mean
(-72.0039687, 44.5343265), never the NRHP point [-72.00410771499998, 44.53419656500006].
Footprint problem: footprint is plain rectangle; U-plan rear court and pavilion relief simplified, porch modelled as projection.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 11.2m/ridge 14.6m from 3.5 stories; Overture height 6.6m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.6 (massing/roof 2.5,
openings/bays 3.0, features 2.5, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Plain tan rectangular block: brick Federal Revival facade, U-plan rear court, relieved end pavilions and 5-bay Tuscan entry porch do not read in render; dormers are small boxes and chimneys/patera frieze absent. Identity: reassigned by size: chosen 9dda093c 33.2m wide matches documented 115.5ft (35.2m); nearer 03437bb8 (25.3m) too small. Both c.10.5m from point. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): End pavilions relieved on principal and rear (U-plan wing) faces with partial pediments, quoin/pilaster strips and 3-bay windows; 5-bay porch given paired Tuscan columns on plinths, full entablature with patera discs, deck and fanlight; dormer row enlarged to photo scale; water-table band added; glazing accent darkened and chimneys returned to brick wall texture. Brick facade is in the wall texture (renderer tan is a texture fallback).
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
