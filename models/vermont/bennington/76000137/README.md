---
nrhp_ref: '76000137'
name: Bennington Post Office
state: vermont
county: Bennington
city: Bennington
address: 118 South St.
gers_id: f65d7dec-6d72-4a96-881b-1219d48ea212
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Low parapeted roof,
  podium, hexastyle portico and regular tall-window rows now read against photos 1/3. Remaining: Doric
  columns/entablature/full-width stair are recessed and weak, shallow central pavilions and Tuscan entablature/parapet
  do not read, 12/12 sash with blind grille windows above are oversize X shapes, and white marble reads
  tan.'
lon: -73.1968407625
lat: 42.8775374
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000137
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Low parapeted
    roof, podium, hexastyle portico and regular tall-window rows now read against photos 1/3. Remaining:
    Doric columns/entablature/full-width stair are recessed and weak, shallow central pavilions and Tuscan
    entablature/parapet do not read, 12/12 sash with blind grille windows above are oversize X shapes,
    and white marble reads tan.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: top point-in-footprint candidate (206m2) rejected as too small for documented 84x60ft
  building; named 'Old Bennington Post Office' footprint reassigned 195m north
sculpt: sculpt.py
anchor:
  lon: -73.1968407625
  lat: 42.8775374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dcd37a64984c52c0f7297dd75670454086af0a2f9c4c52c0270a3e1757704540c2b0b26c9c4c52c0b4af3c484f704540597f958d984c52c05b50ce064f70454088ec2873984c52c059a0826852704540e20cb4f1964c52c0e82c584f52704540cbb3dce3964c52c09f8ec70c5470454065897379984c52c03a819f2754704540dcd37a64984c52c0f7297dd756704540
  bbox:
  - -73.1970474
  - 42.8774117
  - -73.1967096
  - 42.8776578
publishable: false
---

# 76000137 — Bennington Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 f1c9f5e431dec93d5c8ece0e175f043b), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1914 Federal Building/post office, 84x60 ft, 9 bays wide x 6 deep, full story over basement podium, white Vermont marble cladding, low parapeted sheet-metal roof (Sec.7).
- Greek Doric hexastyle-in-antis portico on principal elevation with full-width stair, shallow central pavilions all elevations, 12/12 sash with blind grille windows above, Tuscan entablature/parapet.

## Match decision

reassigned by exact name + documented dimensions; NRHP point appears offset south. Footprint problem: top point-in-footprint candidate (206m2) rejected as too small for documented 84x60ft building; named 'Old Bennington Post Office' footprint reassigned 195m north.
Anchor = footprint ring vertex-mean (-73.1968407625, 42.8775374), never the NRHP point.
Eave 8.6m, total 9.6m; Overture height 10.4.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 2.5,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 3). Largest discrepancy: Low parapeted sheet-metal roof renders as a dark hipped slab, Greek Doric hexastyle-in-antis portico is thin stick columns with no entablature, podium or full-width stair, tall 12/12 sash with blind grille windows above become two rows of narrow slits, and shallow central pavilions/Tuscan entablature-parapet do not read despite correct ashlar/marble tone.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Dark hipped slab replaced by a low inset sheet-metal roof behind a parapet, with Tuscan entablature band; basement podium and water table modelled. Portico rebuilt as hexastyle-in-antis: six thickened Doric columns on a podium, deep entablature and parapet, full-width stair. Shallow central pavilions on all elevations; principal elevation regularised to 9 bays of tall 12/12 sash with blind grille windows above and basement sash, matching rows on side/rear elevations.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 f1c9f5e431dec93d5c8ece0e175f043b). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
