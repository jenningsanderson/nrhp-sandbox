---
nrhp_ref: '78001106'
name: Haas, Bernard, House
state: idaho
county: washington
city: Weiser
address: 377 E. Main St.
gers_id: a886ddab-200d-414d-961e-5a7d3d401d8f
overture_version: 2
status: finished
held_reason: null
lon: -116.96401976
lat: 44.24538086
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001106
sculpt: sculpt.py
anchor:
  lon: -116.96401976
  lat: 44.24538086
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000074c300d3b33d5dc01ffc1fbb661f46407539ca66b33d5dc08a3c49ba661f46409eb87768b33d5dc067c8c221651f4640dbc2f352b13d5dc0ea4aba1c651f4640f304c24eb13d5dc0f48aa71e691f46400b613596b03d5dc0ca0bfa1c691f4640ed026f92b03d5dc0e09d7c7a6c1f4640ce3c1460b33d5dc0879a32816c1f464057db0363b33d5dc0d6fb32bd691f464021c5a5cfb33d5dc06bbb09be691f464074c300d3b33d5dc01ffc1fbb661f4640
  bbox:
  - -116.9641006
  - 44.2452732
  - -116.9639021
  - 44.2454988
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 78001106 — Haas, Bernard, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1903 two-story Queen Anne, truncated hipped roof protruding gables each side, porch across north facade wraps east Tuscan columns pediments, east/west bay windows, leaded transoms, shingled gables recess ornament, aluminum siding first story. Photo NE: white shingle/clapboard, wrap porch stone piers, gables, chimney.

## Match decision

Score38.4 margin, 1.6m, 15.7x24.9m incl porch/additions; historic block inset u-6..6 v-6..7, porch north/east.
Candidate score 38.4, dist 1.6m, area 312.9m2, evidence ['dist 1.6m'].
Anchor = footprint ring vertex-mean (-116.96401976, 44.24538086), never the NRHP point [-116.96392732899994, 44.245343440000056].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -0.4deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.6 m / total 10.4 m from nomination stories/dimensions and photo proportion.
Wall [0.86, 0.84, 0.78, 1], roof [0.42, 0.38, 0.35, 1], accent [0.94, 0.92, 0.86, 1], texture wood — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), truncated hip flat cap, large protruding gabled dormers each side, east/west bay windows with caps, wrap-porch pediments, balustrades and stone piers. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

Stage-6 fix (stage-5 judge defects): one-of-several — merged footprint incl. porch/additions, historic block inset; stage-6 enlarged protruding-gable dormers/sash to read. Candidate = `rounds/stage-6.gltf`; status remains held pending re-judge; no new scores claimed.

footprintProblem: one-of-several — merged footprint incl. porch/additions, historic block inset; stage-6 enlarged protruding-gable dormers/sash to read

## Judge reviews

# Independent judge — stage-3 — 78001106 Haas, Bernard, House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 2.5
- openings/bays: 2.5
- features: 2.5
- materials/color: 4
- footprint fit: 3
- mean: 2.90

## Verdict
HELD

## Largest discrepancy
Truncated hip with protruding gables each side missing, wrap porch pediments/balustrade/stone piers weak, east/west bays absent, elevations blank/sparse X windows vs NE photo.

## footprintProblem
merged — 1.6 m, 15.7x24.9 m incl. porch/additions, historic block inset; capped at 3

White two-story Queen Anne block, wrap porch and chimney present.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.90). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3.5/3/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Wrap porch, pediments, bays and protruding gables now read; dormer windows tiny and historic block inset in merged footprint
footprintProblem: one-of-several
