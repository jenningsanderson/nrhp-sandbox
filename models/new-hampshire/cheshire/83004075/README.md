---
nrhp_ref: 83004075
name: Spur House
state: new-hampshire
county: cheshire
city: Dublin
address: Off Old Common Rd.
gers_id: f40bfd43-98b0-4625-a131-afdd38c8d3cc
overture_version: 4
status: finished
held_reason: null
lon: -72.0675138
lat: 42.9086508
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004075
sculpt: sculpt.py
anchor:
  lon: -72.0675138
  lat: 42.9086508
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008411fb04500452c06e5166834c7445403c31ebc5500452c097e4805d4d744540efad484c500452c091f3fe3f4e744540c921e2e6540452c09ad18f8653744540e606431d560452c07172bf43517445403c31ebc5500452c06e85b01a4b7445408411fb04500452c06e5166834c744540
  bbox:
  - -72.067756
  - 42.908542
  - -72.067384
  - 42.908799
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004075 — Spur House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

1901 Charles A. Platt Georgian Revival, hipped-roof frame house with end chimneys, addition to north in sympathetic proportions, Doric triangular-pedimented doorway, pergola porch and terracing, 6/6 windows incl. large round-arched stair-hall window on facade, paved walled terraces south and west. Photo front facing south: dark 2-story facade, white pedimented entry centre-left, arched stair window right of entry, lower wing right, pergola left.

## Match decision

ASSUMPTIVE identity_held: nearest f40bfd43 307.9m2 dist19.8m score20.2, next candidates 257m+ named Monadnock Dorm/Whitney Gymnasium/Perkin Observatory rejected by name/distance; long outline converges with main+wing+pergola/terraces.
Chosen GERS `f40bfd43-98b0-4625-a131-afdd38c8d3cc` v4, score 20.2, dist 19.8 m,
area 307.9 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.0675138, 42.9086508), never the NRHP point
(-72.06752548599997, 42.908937742000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -37.9°,
   front at -v), roof forms per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: chimneys, porch/pergola/balcony, bands, dormers, steps as
   documented; unseen elevations follow the documented rhythm.

Heights eave 6.2 m / total 8.4 m from nomination storeys and
photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Solid pergola slab replaced with open frame (columns, longitudinal beams, 9 spaced rafters, terrace walls); flat entry canopy replaced with true triangular Doric pediment on entablature with capital/base columns. Window rhythm unchanged. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004075 Spur House
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 4/4/2/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Pergola is a solid roof slab on columns; replace with an open pergola frame and give the entry a true triangular Doric pediment.
footprintProblem: merged
Hipped two-story dark massing, end chimneys, lower wing, regular 6/6 rhythm and large round-arched stair window match text and photo well.
Identity assumptive at 19.8 m; long outline likely merges house, wing, pergola and terraces, so footprint fit is only fair despite exact extent use.
The defining pergola/terrace and pedimented doorway are flattened into slabs, losing Platt's silhouette detail.
Detail pass: arch window and chimneys correct; no window irregularity, but solid pergola roof is a feature regression.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Pergola rafters span unsupported and entry pediment is schematic; add intermediate pergola posts/beams at photo spacing if iterating further.
footprintProblem: merged
Open pergola frame (columns, beams, 9 spaced rafters) and true triangular Doric pediment on entablature fix the prior largest discrepancy; hipped massing, end chimneys and round-arched stair window retained. No window-regularity or silhouette regression vs stage 3. Improvement vs prior mean 3.4; footprint still merged house/wing/pergola/terraces, identity assumptive.
