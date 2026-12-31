---
nrhp_ref: '82000373'
name: Anderson-Elwell House
state: idaho
county: washington
city: Weiser
address: 547 W. 1st St.
gers_id: 799e8fae-9f71-45c9-b3d8-05bb3dd426b6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.971044175
lat: 44.247458574999996
eave_height_m: 6.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000373
sculpt: sculpt.py
anchor:
  lon: -116.971044175
  lat: 44.247458574999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002efdf098263e5dc00c395be5ae1f4640f859c05f273e5dc0e34f5436ac1f46400bff3394243e5dc08b24308caa1f46407742f9cc233e5dc048cd0d3cad1f46402efdf098263e5dc00c395be5ae1f4640
  bbox:
  - -116.9711532
  - 44.2473922
  - -116.9709351
  - 44.2475249
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000373 — Anderson-Elwell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Brick/frame Queen Anne cottage square plan low hipped rear outset, porch outset offset right front, bow bay left front surmounted left-of-center gable, gabled dormer front center, side wall dormers hipped beside, red brick body cut-stone sill/foundation, segmental arches, round hall light right of entrance, shingle upper bands patterns, eave returns. Photo NE: brick lower shingle upper, porch, bow bay, steep hip/gables.

## Match decision

Nearest 799e8fae 8.0m <=25m matching-road (W 1st) assumptive flagged; near-tie f92dc4b8 8.5m next door (Anderson own residence per text) noted ambiguity, nearest rule applied. Square block inset u-5..5.
Candidate score 32.0, dist 8.0m, area 144.5m2, evidence ['dist 8.0m'].
Anchor = footprint ring vertex-mean (-116.971044175, 44.247458574999996), never the NRHP point [-116.97094022199997, 44.24732615400006].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -22.4deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 10.2 m from nomination stories/dimensions and photo proportion.
Wall [0.52, 0.28, 0.2, 1], roof [0.42, 0.36, 0.32, 1], accent [0.86, 0.84, 0.78, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), solid trim slash box replaced by shingle upper band, enlarged bow bay with segmental-arch sash, balustraded offset porch, front/side/rear dormers, segmental-arch rhythm all elevations, eave returns. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 82000373 Anderson-Elwell House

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
Diagonal brick/shingle slash artifact across elevations, bow bay and offset porch undersized, front gabled dormer/side wall dormers weak, segmental-arch rhythm sparse X windows vs NE photo.

## footprintProblem
assumptive — nearest 8.0 m matching-road with near-tie next-door ambiguity noted; capped at 3

Square brick/shingle cottage, low hip, porch columns and chimney present.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.80). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Diagonal artifact gone and bow bay/porch read, but rear is a blank brick slab, dormers tiny and next-door match ambiguity remains
footprintProblem: unsure-match
