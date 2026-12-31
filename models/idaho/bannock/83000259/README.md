---
nrhp_ref: '83000259'
name: Hyde, William A., House
state: idaho
county: bannock
city: Pocatello
address: 429 N. 7th St.
gers_id: e7d5b1c5-4e4b-4340-bdf9-41cb1695b8f8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4446005
lat: 42.869355999999996
eave_height_m: 4.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000259
sculpt: sculpt.py
anchor:
  lon: -112.4446005
  lat: 42.869355999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c334c291761c5cc041b79734466f45407786a92d751c5cc0b41c8de8436f4540c06f8d19721c5cc094ddcce8476f45400c1ea67d731c5cc02178d7344a6f4540c334c291761c5cc041b79734466f4540
  bbox:
  - -112.4447369
  - 42.8692599
  - -112.4444641
  - 42.8694521
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000259 — Hyde, William A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1901-07 1.5-story brick Colonial Revival, roughly square, shallow bays, 4-bay front, complex hipped roof with dormers/gabled ells, enclosed eaves, wrap front porch with pedimented gable on Tuscan columns, round-arched bay window right of door with keystones, 1/1 sash, two tall corbelled chimneys, shed dormer north. Photo from east.

## Match decision

Nearest e7d5b1c5 19.9m <=25m matching-road assumptive flagged; footprint 20.5x10.4m merges porch/side extent, historic square block inset u-2..10.3, demoting overscale. Rejected 585m2 block south.
Candidate score 20.1, dist 19.9m, area 212.3m2, evidence ['dist 19.9m'].
Anchor = footprint ring vertex-mean (-112.4446005, 42.869355999999996), never the NRHP point [-112.444980209, 42.86932514400007].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 41.4deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 8.8 m from nomination stories/dimensions and photo proportion.
Wall [0.52, 0.28, 0.2, 1], roof [0.32, 0.3, 0.28, 1], accent [0.88, 0.84, 0.74, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), protruding round-arch bay with keystone, porch balustrades/pediment entablature, extra dormers and side/rear plain sash. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

Stage-6 fix (stage-5 judge defects): too-big — merged 20.5x10.4m footprint, square 1.5-storey historic block inset; stage-6 rescaled block/eave, removed invented side/rear sash grids, dormers + round-arch bay + pedimented wrap porch. Candidate = `rounds/stage-6.gltf`; status remains held pending re-judge; no new scores claimed.

footprintProblem: too-big — merged 20.5x10.4m footprint, square 1.5-storey historic block inset; stage-6 rescaled block/eave, removed invented side/rear sash grids, dormers + round-arch bay + pedimented wrap porch

## Judge reviews

# Independent judge — stage-3 — 83000259 Hyde, William A., House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 3
- materials/color: 3.5
- footprint fit: 3
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Complex hipped roof/dormers and round-arched bay are weak, wrap porch lacks balustrade/pediment emphasis, windows show X/star muntins, side/rear elevations largely blank.

## footprintProblem
assumptive/merged — nearest 19.9 m matching-road, footprint merges porch/side extent with square block inset; capped at 3

Brick 1.5-story massing, columned porch, two corbelled chimneys and dark roof broadly match east photo.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 3.00). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 2.5/3/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Too-long tall block vs square 1.5-story house; complex hip/dormers and pedimented wrap porch weak, invented side/rear grids
footprintProblem: too-big

## Independent re-judge — stage-6

Method: independent re-judge (not sculptor); rendered `rounds/stage-6.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against stage-5 renders/scores (mean 2.90). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Rescaled lower block, dormers, round-arch bay and pedimented wrap porch now read and invented grids removed; block still long vs roughly square 1.5-storey house in merged footprint, side/rear near-blank
footprintProblem: too-big
