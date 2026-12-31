---
nrhp_ref: '85002159'
name: Rice-Packard House
state: idaho
county: bannock
city: Pocatello
address: 454 N. Hayes Ave.
gers_id: ebfa9985-d10e-44b1-a9d2-4ec253272f5b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.45680855
lat: 42.863152299999996
eave_height_m: 4.4
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002159
sculpt: sculpt.py
anchor:
  lon: -112.45680855
  lat: 42.863152299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001c2e28c23c1d5cc01b2f38de786e45404da48f543a1d5cc0ea4207b87b6e45402336b3f13b1d5cc07ec85bae7e6e4540f2bf4b5f3e1d5cc0afb48cd47b6e45401c2e28c23c1d5cc01b2f38de786e4540
  bbox:
  - -112.4569319
  - 42.8630636
  - -112.4566852
  - 42.863241
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002159 — Rice-Packard House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Queen Anne/Colonial Revival 1.5-story red brick, stone foundation/watertable/sills/lintels, primary roof N-S hipped north gabled south, gables east/west/north, wide eaves with returns, front (west) 3 bays, center entrance sidelights, protruding bays with leaded 1/1 windows, Palladian gable window, panel-columned front porch. Photos from west/south: steep front gable, porch across front.

## Match decision

Point-in-footprint ebfa9985 score90, 15.5x12.8m.
Candidate score 90.0, dist 0.0m, area 198.1m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.45680855, 42.863152299999996), never the NRHP point [-112.45677137799998, 42.863142208000056].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 38.5deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.0 m / total 9.2 m from nomination stories/dimensions and photo proportion.
Wall [0.55, 0.26, 0.2, 1], roof [0.32, 0.3, 0.28, 1], accent [0.88, 0.84, 0.74, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), lowered to low sprawling 1.5-storey eave/hip roof, protruding north/south leaded bays, Palladian gable sash, sidelights, stone watertable, panel-columned balustraded porch, side dormers. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

Stage-6 fix (stage-5 judge defects): none — point-in-footprint; stage-6 steep front cross-gable replacing broad hip, Palladian seated in gable wall, roof-material porch shed (no beige slab), invented dormers removed. Candidate = `rounds/stage-6.gltf`; status remains held pending re-judge; no new scores claimed.

footprintProblem: none — point-in-footprint; stage-6 steep front cross-gable replacing broad hip, Palladian seated in gable wall, roof-material porch shed (no beige slab), invented dormers removed

## Judge reviews

# Independent judge — stage-3 — 85002159 Rice-Packard House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 2.5
- openings/bays: 2
- features: 2
- materials/color: 3.5
- footprint fit: 4
- mean: 2.80

## Verdict
HELD

## Largest discrepancy
Model is a tall steep-roofed block vs low sprawling 1.5-story photo; protruding leaded bays, Palladian gable window, stone watertable/sills and panel-columned porch across front are missing/weak, windows sparse X sash.

## footprintProblem
none — point-in-footprint, 15.5x12.8 m

Red brick palette, front porch/steps and gabled/hipped roof elements are present.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.80). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 2.5/2.5/2.5/3/4 = 2.90
Verdict: HELD
Largest discrepancy: Steep front gable replaced by broad hip; Palladian floats in roof slope, porch enclosed as beige slab, invented dormers
footprintProblem: none

## Independent re-judge — stage-6

Method: independent re-judge (not sculptor); rendered `rounds/stage-6.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against stage-5 renders/scores (mean 2.90). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Steep front cross-gable with Palladian seated in gable wall and roof-material porch replace broad hip/beige slab, invented dormers removed; protruding leaded north/south bays and stone sills/lintels still weak, side elevations sparse
footprintProblem: none
