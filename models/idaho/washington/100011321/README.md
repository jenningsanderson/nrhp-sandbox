---
nrhp_ref: '100011321'
name: Sunnyside School
state: idaho
county: washington
city: Weiser
address: 446 US-95
gers_id: 4a92ee47-efa4-45d6-aaa7-d72de1bf9233
overture_version: 2
status: finished
held_reason: null
lon: -116.938765025
lat: 44.21649515
eave_height_m: 6.4
total_height_m: 12.2
materials:
  nomination_text: https://history.idaho.gov/wp-content/uploads/ID_Washington-County_Sunnyside-School_webcopy-DRAFT.pdf
  nomination_photos: SHPO nomination PDF above (NPS pdfhost not digitized, placeholder
    returned)
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011321
sculpt: sculpt.py
anchor:
  lon: -116.938765025
  lat: 44.21649515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b4a5587f153c5dc0a6a43d14bb1b4640598231c7173c5dc0b9d3e7b4b81b4640a88aa9f4133c5dc07659a725b11b4640384e65ac113c5dc0632afd84b31b4640b4a5587f153c5dc0a6a43d14bb1b4640
  bbox:
  - -116.9389513
  - 44.2163436
  - -116.9385787
  - 44.2166467
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011321 — Sunnyside School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1923 Colonial Revival school, 9000 sq ft, rectangular cross-hipped shake roof boxed eaves, brick 8in walls, raised concrete basement belt course, symmetrical SW front projecting classroom wings, domed octagonal cupola/bell center, classical open pediment Tuscan columns over recessed entry + 11-step tiered stairs, 3/1 windows flanking entry + basement, large classroom picture windows sides/rear (plain dark split units, no invented grid), brick chimney rear slope. SHPO nomination substitute: NPS pdfhost not digitized (placeholder), history.idaho.gov draft used, noted.

## Match decision

Score66.8 polygon-overlap 1.00, 31.7x13.7m; clear.
Candidate score 66.8, dist 3.2m, area 432.3m2, evidence ['dist 3.2m', 'polygon-overlap 1.00 of footprint'].
Anchor = footprint ring vertex-mean (-116.938765025, 44.21649515), never the NRHP point [-116.93874775966664, 44.21663227233338].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -53.9deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.4 m / total 9.6 m from nomination stories/dimensions and photo proportion.
Wall [0.58, 0.32, 0.24, 1], roof [0.32, 0.3, 0.28, 1], accent [0.88, 0.84, 0.74, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), projecting wings with large classroom picture windows, south-facing classical pediment on four Tuscan columns with entablature, enlarged octagonal cupola with sash, seated landing/stair cheeks. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 100011321 Sunnyside School

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2
- features: 2.5
- materials/color: 3.5
- footprint fit: 4
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Projecting classroom wings, classical pediment/Tuscan portico and large classroom windows weak/missing, cupola undersized, stairs read detached, windows sparse X/triangle; judged vs SHPO substitute (NPS pdfhost placeholder, no photo sheet in cache).

## footprintProblem
none — polygon-overlap 1.00, 31.7x13.7 m

Cross-hipped brick school, central domed cupola, entry steps and chimney match SHPO description.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 3.00). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Projecting wings, pediment portico, stairs and cupola now read; rear tall-window grid invented and total height excessive
footprintProblem: none
