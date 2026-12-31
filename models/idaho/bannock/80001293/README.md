---
nrhp_ref: '80001293'
name: Harkness, H. O., Stable Building
state: idaho
county: bannock
city: McCammon
address: 111 S. Railroad St.
gers_id: 2e3cce69-c72c-4c26-87d4-956bace12eb1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.19199760000001
lat: 42.655688999999995
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001293
sculpt: sculpt.py
anchor:
  lon: -112.19199760000001
  lat: 42.655688999999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aa2798d64b0c5cc0b59f3138ef5345405c4535db4b0c5cc069b23511ec534540e14c028a470c5cc01cb9c903ec5345402f2f6585470c5cc068a6c52aef534540aa2798d64b0c5cc0b59f3138ef534540
  bbox:
  - -112.1921299
  - 42.6556401
  - -112.1918653
  - 42.6557379
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001293 — Harkness, H. O., Stable Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1883 two-story frame livery stable, 30.5x71 ft, western boomtown false front, heavy native lumber, metal roof (orig. shingle), slide main door west with smaller door above, boarded window + small door south of it, rear horse door, south side 3+3 windows, south lean-to, cupola removed. Total height 30 ft documented. Photos viewed from west.

## Match decision

Rejected nearest ad092b60 (32.8m, 19.6x7.2m, too small for documented 30.5x71ft). Chosen 2e3cce69 (35.9m) 21.6x10.6m E-W: length exactly 71ft, width incl. south lean-to; size/orientation convergence, assumptive flagged.
Candidate score 4.1, dist 35.9m, area 229.4m2, evidence [].
Anchor = footprint ring vertex-mean (-112.19199760000001, 42.655688999999995), never the NRHP point [-112.19254634499998, 42.65583717000004].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.0 m / total 9.4 m from nomination stories/dimensions and photo proportion.
Wall [0.48, 0.4, 0.32, 1], roof [0.45, 0.46, 0.47, 1], accent [0.88, 0.84, 0.74, 1], texture wood — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), false-front cornice/battens and slide-door rails, south 3+3 plain sash (lower on seated lean-to front with posts/fascia), north/east rhythm added. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 80001293 Harkness, H. O., Stable Building

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2
- features: 2.5
- materials/color: 3
- footprint fit: 3
- mean: 2.70

## Verdict
HELD

## Largest discrepancy
South 3+3 window rhythm and slide-door/false-front detail barely read; lean-to renders as floating grey strips and doors carry X bracing not in evidence.

## footprintProblem
assumptive — chosen footprint 35.9 m away (nearest rejected on size); length converges on documented 71 ft incl. lean-to width, footprint capped at 3

Long two-story frame block, western false front, gabled metal roof and brown wood palette match west photos/Section 7 and documented 30 ft height.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.70). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: False-front slide door and small upper door still read as a trim grid/ladder; east-end openings invented
footprintProblem: unsure-match
