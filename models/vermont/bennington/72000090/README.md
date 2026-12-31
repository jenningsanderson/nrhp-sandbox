---
nrhp_ref: '72000090'
name: Park-McCullough House
state: vermont
county: Bennington
city: North Bennington
address: SW corner of West and Park Sts.
gers_id: cebc47c9-3652-45e7-b9ef-36805e8bcb83
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Dormered mansard,
  verandah extension, porte-cochere and eight chimneys were added and detached turrets removed, but against
  the nomination photo this is a regression in identity: the prominent cupola and corner turret visible
  in the photo are absent/illegible, mansard reads as a flat dark slab, verandah is thin slabs on sticks,
  and tall arched windows are sparse slits on largely blank walls.'
lon: -73.2465428875
lat: 42.928492549999994
eave_height_m: 11.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000090
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Dormered mansard,
    verandah extension, porte-cochere and eight chimneys were added and detached turrets removed, but
    against the nomination photo this is a regression in identity: the prominent cupola and corner turret
    visible in the photo are absent/illegible, mansard reads as a flat dark slab, verandah is thin slabs
    on sticks, and tall arched windows are sparse slits on largely blank walls.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 3.0
footprint_problem: footprint merges main block, verandah and kitchen wing
sculpt: sculpt.py
anchor:
  lon: -73.2465428875
  lat: 42.928492549999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000002431f77fc44f52c0695ec42dd5764540d7db662ac44f52c0b0dc77b1d5764540b44a9f0cc44f52c0ddec0f94db7645407eef2543c44f52c0bf5d9b32dc764540d11b936ac44f52c0188ff74fdc7645409b3347fbc44f52c03c09b65bdc7645406cafaa03c54f52c042fa3779db76454083088211c54f52c05a0ef450db764540a799492fc54f52c08a647e24db764540e7374c34c84f52c00d158843db76454028f9c731c84f52c00195e0c3db764540e0b9f770c94f52c0b9ce75d0db764540d4981073c94f52c096ca8058db7645403eb95cb3cb4f52c0ddbefd6fdb7645400f35c0bbcb4f52c0d25e33afd9764540807d74eaca4f52c002e3cfa6d97645408cb564faca4f52c0e64b5e53d676454069c87894ca4f52c0fe8d2c4fd67645405186aa98ca4f52c0993e856dd5764540822dc088c74f52c081cea44dd5764540ffaac88dc74f52c02256da3dd4764540a07719b4c64f52c052da7635d4764540ee597cafc64f52c0c3610e27d57645403cb8e0b1c44f52c03aac1512d57645402431f77fc44f52c0695ec42dd5764540
  bbox:
  - -73.2468099
  - 42.9283511
  - -73.2463409
  - 42.9285998
publishable: false
---

# 72000090 — Park-McCullough House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 dcab0bd5af5a3fd305498fcc54f42d89), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1865 mansion: 3-story rectangular main block + basement + cupola, clapboard balloon frame, slate mansard roof, bracketed cornice, eight brick chimneys (Sec.7).
- Spacious verandah partly around south, across east and partly north elevations with porte-cochere at main entrance; kitchen wing north side of west elevation; arched windows in photo.

## Match decision

matched score 110.6, point-in-footprint, name 'Park-McCullough Historic House'. Footprint problem: footprint merges main block, verandah and kitchen wing.
Anchor = footprint ring vertex-mean (-73.2465428875, 42.928492549999994), never the NRHP point.
Eave 11.0m, total 17.0m; Overture height 13.8.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 2.5,
openings_bays 2.5, features 2.5, materials_color 3,
footprint_fit 3). Largest discrepancy: Slate mansard renders as a shallow hipped roof, cupola is missing/tiny, corner turrets read as detached conical towers, spacious verandah with porte-cochere is a thin slab on one side, tall arched windows become rectangular slits, bracketed cornice absent, and only ~3 of eight brick chimneys show.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Unevidenced detached corner turrets and the chimney inside the cupola removed. Mansard rebuilt steep with cap, dormer rhythm on all slopes and a bracketed cornice; cupola enlarged and opened with arched windows, cornice band, pyramid cap and finial; verandah extended across the full east elevation and partly across the north (piers, rails, shed roofs) with a proper porte-cochere at the south main entrance; tall arched windows on east/south; all eight brick chimneys modelled; kitchen wing fenestrated.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 dcab0bd5af5a3fd305498fcc54f42d89). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
