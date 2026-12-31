---
nrhp_ref: '73000189'
name: North Bennington Depot
state: vermont
county: Bennington
city: North Bennington
address: Main St. at the Vermont Ry tracks
gers_id: 4462d713-febc-4d8c-9559-a9b073bcf71b
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Banded mansard
  tiers, pedimented dormers, clock disc, encircling canopy and fenestrated baggage room now read against
  the nomination photo. Remaining: canopy is a thin slab on sticks with no bracketed depth, clock tower
  is small, recessed panels/crenellated moulding/stone hoods and cut-marble foundation are illegible,
  and windows are sparse hourglass slits; brick reads tan in render.'
lon: -73.242119875
lat: 42.9322951625
eave_height_m: 7.6
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000189.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000189.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000189
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Banded mansard
    tiers, pedimented dormers, clock disc, encircling canopy and fenestrated baggage room now read against
    the nomination photo. Remaining: canopy is a thin slab on sticks with no bracketed depth, clock tower
    is small, recessed panels/crenellated moulding/stone hoods and cut-marble foundation are illegible,
    and windows are sparse hourglass slits; brick reads tan in render.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
footprint_problem: top candidate rejected as a house north of the tracks; named 'North Bennington Depot'
  footprint reassigned 208m south of NRHP point
sculpt: sculpt.py
anchor:
  lon: -73.242119875
  lat: 42.9322951625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009f6120be824f52c039bde6b0567745404014cc98824f52c07c5cc0705377454072d8220e7e4f52c03a257bdf537745400db4f1167e4f52c0ab7e00ad54774540de7aa8c87c4f52c0c3eee0cc5477454008115fdc7c4f52c051d1a288567745400781f0fc7d4f52c0211ff46c567745400d9de8047e4f52c07403aa24577745409f6120be824f52c039bde6b056774540
  bbox:
  - -73.2423549
  - 42.9322339
  - -73.2419912
  - 42.9323469
publishable: false
---

# 73000189 — North Bennington Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 74b2a5ed6efcc7a918efd78de7e323cd), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1880 brick depot, 2 stories on cut-marble foundation, 1-story brick baggage room east, recessed wall panels with crenellated brick moulding, stone hood mouldings (Sec.7).
- Bracketed wood cornice, mansard roof in alternating light/dark slate bands, pedimented dormers with round-arch windows, end chimneys; 2-story central south pavilion with mansard clock tower; bracketed canopy encircling building.

## Match decision

reassigned by exact name + depot programme; top candidate explicitly rejected. Footprint problem: top candidate rejected as a house north of the tracks; named 'North Bennington Depot' footprint reassigned 208m south of NRHP point.
Anchor = footprint ring vertex-mean (-73.242119875, 42.9322951625), never the NRHP point.
Eave 7.6m, total 14.0m; Overture height 10.5.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 3,
footprint_fit 3). Largest discrepancy: Alternating-band slate mansard renders as a steep hip/gable roof with no pedimented round-arch dormers, central mansard clock tower is a small pyramid, bracketed canopy encircling the building is a partial thin slab on sticks, recessed panels/crenellated moulding/stone hoods are absent, windows are sparse and end chimneys are oversize cylinders.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Mansard rebuilt in alternating light/dark slate bands (tiered hips) with pedimented dormers and round-arch dormer windows on both slopes; central pavilion/clock tower enlarged with banded mansard tiers and a clock disc; bracketed canopy extended to encircle the building (west and both ends, with columns); recessed front panels with stone hood mouldings and crenellated brick moulding; cut-marble foundation band; oversize centre chimneys replaced by end chimneys; baggage room fenestrated.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 74b2a5ed6efcc7a918efd78de7e323cd). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
