---
nrhp_ref: '77000470'
name: Baptist Church
state: idaho
county: washington
city: Weiser
address: E. Main and 8th Sts.
gers_id: 2613f9ae-e78c-4864-93b7-93bc52115ee4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9561468
lat: 44.245945750000004
eave_height_m: 4.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000470
sculpt: sculpt.py
anchor:
  lon: -116.9561468
  lat: 44.245945750000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e73fff98313d5dc06d63a2f77c1f4640337beaa2323d5dc02ba226fa7c1f46401c391ca7323d5dc063997e89781f4640db7dd81c313d5dc0109b2386781f46407c5e961b313d5dc0cea55df1791f4640dbf3a1b0303d5dc039e686f0791f46405255b2ad303d5dc0900b73277d1f4640e73fff98313d5dc0ba8a20297d1f4640e73fff98313d5dc06d63a2f77c1f4640
  bbox:
  - -116.9562166
  - 44.2458656
  - -116.9560961
  - 44.2460071
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000470 — Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1885 Queen Anne Baptist/Advent Christian church, large corner tower entry, belfry openings in shingled steeple panels, 15/1 sash colored upper (plain dark), shed hoods bracketed, sunburst gable over entry + front hood, corner-block frames, rear tower addition, front gable oriel covered. Photo front/side SE: white frame, steep pyramidal steeple finial, nave gable, tower shingle upper.

## Match decision

Score34.3 margin, 5.7m, 15.6x9.5m; chosen 2613f9ae.
Candidate score 34.3, dist 5.7m, area 135.9m2, evidence ['dist 5.7m'].
Anchor = footprint ring vertex-mean (-116.9561468, 44.245945750000004), never the NRHP point [-116.95603634999998, 44.24588086500006].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 89.7deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 4.6 m / total 13.5 m from nomination stories/dimensions and photo proportion.
Wall [0.86, 0.84, 0.78, 1], roof [0.42, 0.38, 0.34, 1], accent [0.88, 0.84, 0.74, 1], texture wood — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), widened corner tower with shingled upper panels and belfry arch sash on all faces, sunburst gable disc/rays, bracketed entry and window hoods, 15/1 tall sash rhythm with transom bars. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 77000470 Baptist Church

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2
- features: 2.5
- materials/color: 4
- footprint fit: 3.5
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Corner tower too narrow/pointed with belfry openings and shingled steeple panels missing, sunburst gable/hoods and 15/1 sash rhythm weak, nave elevations sparse.

## footprintProblem
none — 5.7 m chosen footprint 15.6x9.5 m, clear margin

White frame nave, steep pyramidal steeple/finial and corner tower match SE photo.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 3.00). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/2.5/4/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Steeple still squat with belfry openings and sunburst gable missing; nave sash rhythm improved
footprintProblem: none
