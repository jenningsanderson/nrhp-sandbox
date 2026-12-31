---
nrhp_ref: '71000025'
name: Marble House
state: rhode-island
county: Newport
city: Newport
address: 596 Bellevue Ave.
gers_id: cee25e3d-0c55-448b-92a0-85bbb00627ee
overture_version: 2
status: finished
lon: -71.3056102
lat: 41.4620837
eave_height_m: 13.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000025
sculpt: sculpt.py
anchor:
  lon: -71.3056102
  lat: 41.4620837
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005962afc18cd351c013ebf93f2cbb4440bbb9539591d351c0026c9b3d2bbb444092b06f2791d351c0fe7854a126bb444014e8137992d351c093dc065a26bb44408cedff2d92d351c0b22f343223bb4440863364e190d351c05f8dfd7623bb4440a407f47890d351c0793d98141fbb44401215aa9b8bd351c0b43ba41820bb4440656f29e78bd351c0e8e6d14323bb44404c6c3eae8dd351c0a19630e422bb444082c41b3e8ed351c0b5920cef28bb44404de5a37b8cd351c0d363004d29bb44405962afc18cd351c013ebf93f2cbb4440
  bbox:
  - -71.305815
  - 41.461886
  - -71.305396
  - 41.4622879
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000025 — Marble House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 b411832f6380f267), verified standalone from the folder.
Rendered facade-facing and compared with the nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1888-92 Richard Morris Hunt: 'two principal storeys upon an inconspicuous basement, and a third or penthouse storey concealed behind a roof balustrade'; 'U-shape: entrance facade faces west on Bellevue Avenue, indented principal elevation overlooks sea to east'; 'white Tuckahoe marble'; 'entrance pavilion centre of west front has a tetrastyle unpedimented portico using full Roman Corinthian vocabulary'; 'three wide bays each side of portico; five bays deep; rear wings each two bays, four in rear centre'; 'Corinthian order carried fully around, bays separated by colossal fluted pilasters; above ornate entablature, balustrade rims house'; 'round-headed windows first floor, flat-capped second, two flat belt courses between'; paved balustraded terrace east between projections. Photo: west portico four colossal columns, balustrade, arched ground windows.

## Match decision

Confident named: cee25e3d v2 'Marble House' score 59.9, dist 35.1m from parcel point, polygon-overlap 1.00, area 904.8m2; U-plan in frame (west portico projection, east wings, indented east centre) exactly as documented. Tea House candidate is separate garden building, not modelled.
Chosen GERS cee25e3d-0c55-448b-92a0-85bbb00627ee (Overture version 2, score 59.9, dist 35.1m, area 904.8m2).
Anchor = footprint ring vertex-mean (-71.3056102, 41.4620837), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. Two principal storeys + penthouse third behind roof balustrade, colossal Corinthian order; eave/entablature 13m, penthouse 15m; Overture h9.0 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Judge reviews

# Judge review — 71000025 Marble House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/71000025-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Dark penthouse roof slab reads as a visible roof storey rather than concealed behind balustrade; colossal pilasters too faint
footprintProblem: one-of-several

## Identity / match

Confident named: cee25e3d 'Marble House' score 59.9, 904.8m2, U-plan with west portico projection and indented east centre; Tea House separate, not modelled (one-of-several).

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: U-shape, two principal storeys + penthouse, west entrance pavilion, east wings/terrace.
- Openings: round-headed first floor, flat-capped second, belt courses; windows narrow.
- Features: tetrastyle Corinthian portico, roof balustrade, east paved balustraded terrace present.
- Materials: white marble plausible. No blank materials.
- Footprint: U-plan exact in named footprint.

## Fix list (next round)

1. Conceal penthouse behind balustrade (lower, marble tone); strengthen colossal pilasters/entablature.
2. Widen bays/windows to documented three wide bays each side of portico.
