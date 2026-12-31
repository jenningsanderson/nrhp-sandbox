---
nrhp_ref: '78001108'
name: St. Luke's Episcopal Church
state: idaho
county: washington
city: Weiser
address: E. 1st and Liberty Sts.
gers_id: a08d9121-13a5-4cda-88d5-7536a654360f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.96778345625
lat: 44.2481492375
eave_height_m: 4.8
total_height_m: 15.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001108
sculpt: sculpt.py
anchor:
  lon: -116.96778345625
  lat: 44.2481492375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009d4022b7f03d5dc0eac2595bc21f4640fc5f64b8f03d5dc04a5b012ac11f464027bad342ee3d5dc0381e2224c11f4640687b4f40ee3d5dc060ab048bc31f46404546ac6aee3d5dc0f56adb8bc31f4640e5266a69ee3d5dc006465ed6c41f4640b6018ef3ed3d5dc0728687d5c41f464057e24bf2ed3d5dc0dc3642f5c51f464032a4d46ff03d5dc059b44afac51f4640f0e25872f03d5dc09c679192c31f464055320054f13d5dc0c6e63e94c31f4640f612be52f13d5dc066aabb0dc51f4640135443d1f23d5dc0b9a81611c51f464090d14bd6f23d5dc0f1434a58c01f4640024bae62f13d5dc09e45ef54c01f46400d6c9560f13d5dc07f82305cc21f46409d4022b7f03d5dc0eac2595bc21f4640
  bbox:
  - -116.9679466
  - 44.248057
  - -116.9676481
  - 44.2482293
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001108 — St. Luke's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1892 frame Gothic parish church, inset steeple open Gothic belfry, bowed triangular stained window above gabled vestibule, each side 3 lancet stained windows, 1942 parish hall U-plan, bargeboards. Photo SW: white frame, spire, nave + hall wing triple lancets.

## Match decision

Score45.9 name-sim exact St Luke's, 19.1m (point offset), chosen a08d9121; rejected St Agnes footprint. 19.1x23.7m U-plan.
Candidate score 45.9, dist 19.1m, area 312.9m2, evidence ['dist 19.1m', "name-sim 1.00 'St. Luke's Episcopal Church'"].
Anchor = footprint ring vertex-mean (-116.96778345625, 44.2481492375), never the NRHP point [-116.96743278699995, 44.24804546400003].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 89.7deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 4.8 m / total 13.8 m from nomination stories/dimensions and photo proportion.
Wall [0.78, 0.76, 0.7, 1], roof [0.4, 0.37, 0.34, 1], accent [0.86, 0.84, 0.78, 1], texture wood — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), gabled U-plan parish-hall wings with triple lancets on end/south/east, enlarged nave 3-lancet rhythm, bowed triangular stained window with stepped bargeboards, open belfry lancets/corner columns. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

Stage-6 fix (stage-5 judge defects): none — U-plan footprint incl. parish hall; stage-6 taller open belfry/steep spire, bowed triangular window as seated accent triangle, bold bargeboards. Candidate = `rounds/stage-6.gltf`; status remains held pending re-judge; no new scores claimed.

footprintProblem: none — U-plan footprint incl. parish hall; stage-6 taller open belfry/steep spire, bowed triangular window as seated accent triangle, bold bargeboards

## Judge reviews

# Independent judge — stage-3 — 78001108 St. Luke's Episcopal Church

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2
- features: 2.5
- materials/color: 3.5
- footprint fit: 3
- mean: 2.80

## Verdict
HELD

## Largest discrepancy
Parish hall renders hipped instead of gabled U-plan wing, triple lancets and side 3-lancet rhythm mostly missing, bowed triangular window/bargeboards weak.

## footprintProblem
assumptive-offset — name-sim exact but NRHP point 19.1 m offset, U-plan footprint chosen over St Agnes; capped at 3

White frame Gothic nave, inset steeple/open belfry and gabled vestibule match SW photo.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.80). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Parish-hall gable and triple lancets now read; steeple squat and bowed triangular window/bargeboards weak
footprintProblem: none
