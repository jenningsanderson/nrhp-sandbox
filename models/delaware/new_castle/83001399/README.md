---
nrhp_ref: '83001399'
name: Morrow, James, House
state: delaware
county: new_castle
city: Newark
address: 1210 Ogletown Rd.
gers_id: be8763ce-c925-40b4-961d-465cea752969
overture_version: 1
status: held
lon: -75.72614885
lat: 39.686476025
eave_height_m: 4.7
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001399
anchor:
  lon: -75.72614885
  lat: 39.686476025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000093ad896077ee52c0d5038b68e0d74340eb1a2d077aee52c0219b9abae1d74340c181dab97aee52c02f83d668ded74340da8129b979ee52c03b037ee8ddd743401b71b7da79ee52c030134548ddd74340ce91f01879ee52c05303cde7dcd74340bc26ffee78ee52c0b21f73afddd743409998d30a78ee52c03618343eddd7434093ad896077ee52c0d5038b68e0d74340
  bbox:
  - -75.7262406
  - 39.686429
  - -75.7260362
  - 39.6865762
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001399 — Morrow, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text N-224: 'stuccoed, one-and-a-half story, gambrel-roofed dwelling... five bay, center hall, double pile plan rests on a raised basement'; 'three gable dormers on both the facade and rear'; 'Two stuccoed interior end chimneys... rise from each endwall'; east shed wing. Photo p.1 SE view confirms gambrel profile, dormers, porch, wing.

## Match decision

Top candidate chosen: exact Overture name, polygon-overlap 1.00. NRHP point 261.8 m away is a parcel locator, not the house. Warehouse-scale unnamed candidates rejected.
Chosen GERS be8763ce-c925-40b4-961d-465cea752969 v1, score 46.7, dist 261.8 m,
area 180.0 m2, Overture height None, sources ['OpenStreetMap'],
name 'James Morrow House', evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.67 'James Morrow House'"].
NRHP point [-75.72305045143105, 39.6861657567347] (never the anchor).
Anchor = footprint ring vertex-mean (-75.72614885, 39.686476025), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

Main block 14.6x11.8 m, raised basement, gambrel roof, 3+3 dormers, 4 chimneys, flat centre porch in footprint protrusion.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/pilasters/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.7 m, total 9.0 m. Raised basement + 1.5 stories: eave 4.7 m, gambrel ridge 8.0 m, chimneys 9.0 m from Photo p.1 proportions; no Overture height.
Uncertainties: East shed-roof frame wing (Text + Photo p.1) absent from footprint — demolished or unmapped; not modelled. Rear openings follow facade rhythm.

Stage-5 fix (NF23): added documented east one-story shed-roof frame wing
(~5.4x7.0 m, pale siding, roof falling 4.05 m at endwall to 3.15 m east
eave, south window+door, east door+paired window, Photo p.1 proportions;
not in Overture footprint). East endwall first-story sash kept only south
of wing; gambrel sash retained above wing roof. candidate.gltf =
rounds/stage-5.gltf (cmp verified), render viewed: wing restores
silhouette, no bay/window regularity regression.

## Judge reviews

# Judge — 83001399 Morrow, James, House (NJ23, separate critical judge)

Final scores: 3.0/3.5/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Documented east one-story shed-roof frame wing (Text + Photo p.1) is absent, shortening the silhouette by roughly a third.
footprintProblem: too-small

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stuccoed 1.5-story gambrel massing, raised basement, five-bay facade, centre porch, 3+3 dormers and four stuccoed end chimneys are present and regular; however the gambrel end profile reads largely as a plain gable in render, semicircular porch stairs are simplified to straight steps, and scroll-bracket/frieze detail is token. Materials: WALL palette [0.82,0.78,0.68] stucco texture (embedded texture mean RGB 209,197,173; wall material has baseColorTexture and no baseColorFactor, so the renderer's pale default is not the model color), roof baseColorFactor [0.32,0.31,0.30] asphalt-dark, trim [0.88,0.83,0.72]; basement is not materially differentiated from trim. Footprint is the named main block plus porch protrusion, but excludes the east wing.
Identity: Confirmed — exact Overture name 'James Morrow House' and form match nomination; NRHP point is a parcel locator, not the house. No regularity/regression defect in bays/windows; silhouette defect is the missing wing and flattened gambrel ends.

## Re-judge — stage 5 (NR18, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Gambrel end profile still reads largely as a plain gable and the centre porch keeps straight steps/token scroll brackets vs the documented semicircular stairs and paneled frieze.
footprintProblem: none
Justification: Photo p.1 (cache-NC24) + stage-5 render viewed; candidate == rounds/stage-5.gltf. Stage-5 fix verified: east one-story shed-roof frame wing (~5.4x7.0 m, south window+door, east door+paired window) restores the missing third of the silhouette, east sash correctly kept south of/above wing; no bay/window regularity regression (five-bay facade, 3+3 dormers, four end chimneys intact). Held on mean <3.5, features thin. Materials palette: wall textured stucco (baseColorFactor null, texture mean RGB 209,197,173), roof [0.32,0.31,0.30] asphalt-dark, trim [0.88,0.83,0.72] also used for wing siding/basement (not differentiated), accent [0.15,0.18,0.16] shutters. Identity confirmed (exact Overture name 'James Morrow House'); wing is beyond the Overture footprint, from photo proportions.
