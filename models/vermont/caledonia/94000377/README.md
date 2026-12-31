---
nrhp_ref: '94000377'
name: Cote Apartment House
state: vermont
county: Caledonia
city: St. Johnsbury
address: 16 Elm St.
gers_id: 004da493-97f4-432c-94f8-8f12bdb0ff71
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Two-story Queen
  Anne porch wrapping front and south sides with decks, columns, rails and brackets at both levels, plus
  lightened clapboard, fixes the stage-3 thin-slab porch discrepancy; still held because openings behind
  the porch are sparse, stained-glass perimeter sash does not read, the rear shed reads as an odd tower
  mass, porch projections extend beyond the footprint, and identity is assumptive-nearest just under threshold
  (6.1 m, score 33.9).
lon: -72.01046215
lat: 44.42179085
eave_height_m: 9.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000377
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Two-story Queen
    Anne porch wrapping front and south sides with decks, columns, rails and brackets at both levels,
    plus lightened clapboard, fixes the stage-3 thin-slab porch discrepancy; still held because openings
    behind the porch are sparse, stained-glass perimeter sash does not read, the rear shed reads as an
    odd tower mass, porch projections extend beyond the footprint, and identity is assumptive-nearest
    just under threshold (6.1 m, score 33.9).
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
footprint_problem: 'none: porch/shed modelled as projections'
sculpt: sculpt.py
anchor:
  lon: -72.01046215
  lat: 44.42179085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000061325530aa0052c06050f05eff35464042e2c391ac0052c0bf863b72ff354640e3d98aa2ac0052c02630421dfb354640022a1c41aa0052c0c7f9f609fb35464061325530aa0052c06050f05eff354640
  bbox:
  - -72.0105368
  - 44.4217236
  - -72.0103875
  - 44.4218581
publishable: false
---

# 94000377 — Cote Apartment House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 3-story flat-roofed late Italianate apartment house c.1914, 4x2 bays, three flats, clapboards, brick foundation, wide eaves on scrollsawn brackets, frieze/moulded cornice (Section 7).
- 2-story Queen Anne porch wraps east front and south side sheltering entrances; square Queen Anne sash with stained-glass perimeter lights; 1/1 and 2/2 sash with cornice caps; attached 2-story shed.
- Footprint 14.6x11.6m matches 4x2-bay block. Photos show porch wrap and flat roof.

## Match decision

assumptive-nearest (6.1m, score 33.9 just under threshold; size/form match). Chosen 004da493-97f4-432c-94f8-8f12bdb0ff71 score 33.9, dist 6.1m,
area 170.2m2, Overture height 10.2, name None,
evidence ['dist 6.1m']. Anchor = footprint ring vertex-mean
(-72.01046215, 44.42179085), never the NRHP point [-72.01061295299996, 44.42174724800003].
Footprint problem: none: porch/shed modelled as projections.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.6m flat roof (3 stories); Overture height 10.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.2 (massing/roof 3.5,
openings/bays 3.0, features 2.5, materials/color
3.0, footprint fit 4.0). Largest discrepancy:
Flat-roof 3-story massing fits but 2-story Queen Anne porch wrapping front/south reads only as thin far-side slabs; scroll brackets, stained-glass sash and shed weak, walls plain tan. Identity: assumptive-nearest (6.1m, score 33.9 just under threshold; size/form match). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Two-story Queen Anne porch wrapped around front and south sides (decks, entablatures, hip roof, columns, rails, brackets at both levels); stained-glass perimeter-light sash framed on the front; south eave brackets, brick foundation band and shed cornice added; walls lightened to white clapboard.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
