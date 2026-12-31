---
nrhp_ref: 03001369
name: Wilson House
state: idaho
county: washington
city: Cambridge
address: 75 N 5th St.
gers_id: 43fdad7d-5989-4e0a-a810-ae71b4017cf7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.68167094285715
lat: 44.575884200000004
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001369
sculpt: sculpt.py
anchor:
  lon: -116.68167094285715
  lat: 44.575884200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000001fc1e84da02b5dc0dd7bb8e4b84946403673486aa12b5dc06de0b31ab7494640d7677341a22b5dc050cd40c0b5494640496ea873a02b5dc03fb03e79b34946401419671d9f2b5dc0a39d899fb5494640e4045c46a02b5dc019e25817b749464061b312a99f2b5dc01924d813b84946401fc1e84da02b5dc0dd7bb8e4b8494640
  bbox:
  - -116.6817783
  - 44.5757896
  - -116.6815866
  - 44.575955
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001369 — Wilson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1903 1.5-story wood-frame Queen Anne, 28x54 ft, hipped roof flared eaves + secondary hip, front NW balanced asymmetry, stone foundation, weatherboards, open gable over porch with verge ornament, spindlework porch turned posts, polygonal bay tent roof adjacent, dormers 2 SW +1 NE hipped, 1/1 sash, two corbelled brick chimneys, side/back porches. Photos NW/east.

## Match decision

Nearest 43fdad7d 7.3m <=25m matching-road (N 5th) assumptive flagged; 11.7x14.2m L footprint, documented 28ft width inset, length incl porch/bay.
Candidate score 32.7, dist 7.3m, area 131.7m2, evidence ['dist 7.3m'].
Anchor = footprint ring vertex-mean (-116.68167094285715, 44.575884200000004), never the NRHP point [-116.68158432699994, 44.57575839800006].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -41.3deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 4.6 m / total 7.6 m from nomination stories/dimensions and photo proportion.
Wall [0.42, 0.46, 0.42, 1], roof [0.32, 0.3, 0.28, 1], accent [0.86, 0.84, 0.78, 1], texture wood — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), lowered tall walls to 1.5-storey flared hip, neutral weatherboard (green undocumented), spindlework porch rails/brackets, polygonal bay sash, hipped dormer caps, denser sash. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 03001369 Wilson House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 2.5
- openings/bays: 2
- features: 2.5
- materials/color: 2.5
- footprint fit: 3
- mean: 2.50

## Verdict
HELD

## Largest discrepancy
Low flared-hip 1.5-story house renders tall-walled; spindlework wrap porch, polygonal bay rhythm and hipped dormers weak/missing, X windows, green wall colour undocumented in B&W evidence.

## footprintProblem
assumptive — nearest 7.3 m matching-road, L footprint with documented width inset; capped at 3

Hipped roof, two chimneys, porch and bay tent roof are present vs NW/east photos.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.50). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/2.5/3/2.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Side windows are oversized black slabs in invented grids; dormers float tiny on roof and beige wall/chimneys undocumented
footprintProblem: unsure-match
