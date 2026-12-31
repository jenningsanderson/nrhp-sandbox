---
nrhp_ref: 82001688
name: Chamberlin House
state: new-hampshire
county: merrimack
city: Concord
address: 44 Pleasant St.
gers_id: 384c40b3-c213-4b97-b4fa-1b02a76bb873
overture_version: 2
status: finished
lon: -71.538123
lat: 43.20351125
eave_height_m: 7.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001688.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001688.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001688
sculpt: sculpt.py
anchor:
  lon: -71.538123
  lat: 43.20351125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003cbce7c072e251c04c5299620e9a45409d12109370e251c072f8a413099a45409e60ff756ee251c0d789cbf10a9a45403d0ad7a370e251c0e0675c38109a45403cbce7c072e251c04c5299620e9a4540
  bbox:
  - -71.538254
  - 43.203402
  - -71.537992
  - 43.20362
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001688 — Chamberlin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1886 Queen Anne/Shingle 2.5-storey hip-roofed frame dwelling, projecting gables/wings/bays/towers/porches; clapboard first storey, flared shingled second storey, fieldstone/granite foundation, green slate roof; south facade: deep balustraded porch left with three-sided bay above under bracketed gable, centre rectangular windows, circular corner tower right with curved sash, moulded cornice, ogee slate dome; east two-storey three-sided bay + patterned-shingle gable + dormer; west large arched stair window, splayed wing, cantilevered attic bay; rear porch + hip-roofed wing; three corbelled chimneys; 9/2 sash. Photo 1 (south+east) viewed.

## Match decision

confident: score 62.1, dist 2.2m, name-sim 0.97 'Chamberlain House', area 252m2, 12.2x20.9m; next Langmaid-Stratton House 18.6m rejected by name. Tower/porch/bays inset within rectangular outline. Chosen GERS `384c40b3-c213-4b97-b4fa-1b02a76bb873` v2, score 62.1,
dist 2.2 m, area 252 m². Anchor = footprint ring
vertex-mean (-71.538123, 43.20351125), never the NRHP point [-71.53800992899994, 43.20342813500008].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.
5. Fix: east two-storey three-sided projecting bay with shingle gable, west splayed wing + cantilevered attic bay on brackets with arched stair window, clapboard first vs shingled second storey with flare moulding, chimneys capped <=11.8m, east flat windows cleared of bay. Judge 3.00 HELD; awaiting re-judge.

Eave 7.6m/total 11.8m: 2.5 storeys + hip roof/tower dome from Photo 1; Overture height 7.48m corroborates eave. Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 82001688 Chamberlin House
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 3/3/3/3/3 = 3.00
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: East two-storey three-sided bay and west splayed wing/cantilevered bay are flattened or missing; add the projecting bays that define the Queen Anne/Shingle silhouette.
footprintProblem: none

Hip-roofed main block, circular corner tower with steep cone for the ogee dome, rear hip wing and porch bay give the general massing within the 12.2x20.9m outline.
Front centre windows, porch balustrade and west arched stair window are present, but east elevation is a flat wall of regular windows instead of a projecting two-storey bay.
Uniform tan walls lose the clapboard first storey versus flared shingled second storey; green slate roof is correct.
Three chimneys are modelled but rise above the stated 11.8m total; dormer placement is only partly documented.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: New east/west bays project ~1.25 m beyond the rectangular Overture outline; verify bay projection against footprint/photo and restore granite foundation read.
footprintProblem: none
Improvement from 3.00: east two-storey three-sided bay, west splayed wing/cantilevered attic bay with brackets and arched stair window, and clapboard-vs-shingled storeys with flare now define the silhouette.
Windows in bays are regular, chimneys capped at 11.8 m, no complexity-without-evidence regression; materials distinction is colour-only and foundation/porch detail remain coarse.
