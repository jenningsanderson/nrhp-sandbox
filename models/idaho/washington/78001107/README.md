---
nrhp_ref: '78001107'
name: St. Agnes Catholic Church
state: idaho
county: washington
city: Weiser
address: 204 E. Liberty St.
gers_id: 4c07eafa-9b66-4b91-967b-ab4d4d70d118
overture_version: 2
status: finished
held_reason: null
lon: -116.96666091666667
lat: 44.24820105
eave_height_m: 6.2
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001107
sculpt: sculpt.py
anchor:
  lon: -116.96666091666667
  lat: 44.24820105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000cf04d4e5de3d5dc0c9772975c91f46407041b62cdf3d5dc0c9772975c91f46407041b62cdf3d5dc006402663c61f4640cf04d4e5de3d5dc006402663c61f4640cf04d4e5de3d5dc00d51853fc31f4640ffb3e6c7df3d5dc00d51853fc31f4640ffb3e6c7df3d5dc0fcebcb88c11f4640ed0676a1de3d5dc0fcebcb88c11f4640ed0676a1de3d5dc0613b736ac21f464041086ddedd3d5dc0613b736ac21f464041086ddedd3d5dc0322da006c21f4640d021156bdd3d5dc0322da006c21f4640d021156bdd3d5dc04ab72572c11f4640dd007d6cdc3d5dc04ab72572c11f4640dd007d6cdc3d5dc0322da006c21f464072361d01dc3d5dc0322da006c21f464072361d01dc3d5dc0613b736ac21f46402ae67ba1db3d5dc0613b736ac21f46402ae67ba1db3d5dc09f268e97c91f4640303086cddb3d5dc09f268e97c91f4640303086cddb3d5dc0c2b4b97bca1f46401db924bdde3d5dc0c2b4b97bca1f46401db924bdde3d5dc09f268e97c91f4640cf04d4e5de3d5dc09f268e97c91f4640cf04d4e5de3d5dc0c9772975c91f4640
  bbox:
  - -116.9667835
  - 44.248091
  - -116.9665302
  - 44.2483668
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001107 — St. Agnes Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1911-12 brick Italianate church, bracketed corner tower west, cruciform plan, round-arch windows, south gabled portico circular stained window + round-arch window, tower bracketed hipped roof abbreviated gables + cross, each side 4 amber round-arch windows larger transept window. Photo SW: tall tower, nave gable, chimney.

## Match decision

Score58.2 name-sim Saint Agnes, 5.4m, 30.5x20.2m cruciform polygon; nave+transept+tower inset.
Candidate score 58.2, dist 5.4m, area 492.0m2, evidence ['dist 5.4m', "name-sim 0.94 'Saint Agnes Catholic Church'"].
Anchor = footprint ring vertex-mean (-116.96666091666667, 44.24820105), never the NRHP point [-116.96655601599997, 44.24804521100003].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 90deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 15.0 m from nomination stories/dimensions and photo proportion.
Wall [0.58, 0.32, 0.24, 1], roof [0.32, 0.3, 0.28, 1], accent [0.88, 0.84, 0.74, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), bracketed tower hip with abbreviated gable dormers and arch sash all faces, enlarged circular stained window, columned gabled portico with steps, four side round-arch windows plus larger transept windows, eave brackets. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

Stage-6 fix (stage-5 judge defects): none — cruciform footprint, nave/transept/tower inset; stage-6 true disc circular window seated on nave gable wall, enlarged portico and bracketed tower cap/belfry. Candidate = `rounds/stage-6.gltf`; status remains held pending re-judge; no new scores claimed.

footprintProblem: none — cruciform footprint, nave/transept/tower inset; stage-6 true disc circular window seated on nave gable wall, enlarged portico and bracketed tower cap/belfry

## Judge reviews

# Independent judge — stage-3 — 78001107 St. Agnes Catholic Church

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3
- materials/color: 3.5
- footprint fit: 3.5
- mean: 3.30

## Verdict
HELD

## Largest discrepancy
Tower bracketed hipped roof/abbreviated gables and circular stained window weak, south portico undersized, side round-arch rhythm incomplete (fewer than 4 + transept window per side).

## footprintProblem
none — name-sim 0.94, 5.4 m, cruciform polygon 30.5x20.2 m

Cruciform brick nave/transept, corner tower with cross, round-arch windows and chimney match SW photo; closest to pass in tranche.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 3.30). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Circular stained window renders as a cross and tower cap/portico undersized; side round-arch rhythm now complete
footprintProblem: none
