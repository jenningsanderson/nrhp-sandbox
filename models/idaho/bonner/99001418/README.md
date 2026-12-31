---
nrhp_ref: '99001418'
name: Lamb Creek School
state: idaho
county: bonner
city: Priest River
address: 28769 North Highway 57
gers_id: 6e6d627e-abd1-4169-81ce-fa4bce2cc656
overture_version: 2
status: finished
held_reason: null
lon: -116.93881684166666
lat: 48.52617273333333
eave_height_m: 3.1
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001418
sculpt: sculpt.py
anchor:
  lon: -116.93881684166666
  lat: 48.52617273333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000012499979173c5dc0a3f7d73c5843484018def64e163c5dc0dafc6431564348402b97d75b143c5dc0c7438424584348408be7c7ba133c5dc06ed0a80a5743484044520b25133c5dc080c5d0a0574348406db713db133c5dc06d2695df58434840977e784c133c5dc0435f306e59434840fa2070c9163c5dc08e12aa8a5f434840765089eb183c5dc07d23ba675d4348407dff8b0c173c5dc0840607205a4348403625b440163c5dc060a0b5ec5a43484007e9ceb8153c5dc0431779fe5943484012499979173c5dc0a3f7d73c58434840
  bbox:
  - -116.939021
  - 48.5260679
  - -116.9386685
  - 48.5263532
publishable: true
footprint_problem: too-big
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

# 99001418 — Lamb Creek School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Single-story gable-front peeled-log CCC school on concrete foundation, hand-planed logs without chinking, standing-seam metal roof, shingled front gable with exposed log rafters, front door flanked by wood sash windows, north side single sliding sash, south bank of five 1/1 sash, small 12ft rear addition in half-log siding linked by covered walkway to shed; converted to Priest Lake Library. Photos: west front, NW, north, SW.

## Match decision

Nearest candidate 15.2m named 'Priest Lake Public Library' (the school's documented later use), area 361m2 merged with rear addition/shed; historic log school modelled at documented scale inset at west end, addition/shed demoted. Merged-footprint flag. Rejected blocks 425m+ away.
Confidence: medium-high (name/use convergence, merged). Candidate score 24.8, dist 15.2m,
area 360.9m2, Overture height 4.086583137512207.
Anchor = footprint ring vertex-mean (-116.93881684166666, 48.52617273333333), never the NRHP point
(-116.93887942699996, 48.52593125000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 37°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 3.1 m / total 5.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.36, 0.26, 0.18, 1], roof [0.55, 0.56, 0.58, 1], accent [0.92, 0.9, 0.85, 1], texture log.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Front door now reads between flank sash with seated steps (plain dark sash, wall baseColorFactor, openings offset from model centre of merged footprint); roof rescaled to documented gable-front proportions with shingled gable, exposed rafter brackets and gable vent; south five-sash bank and north single sash retained, rear addition/walkway/shed rebuilt seated at demoted scale instead of compressed; chimney capped at documented total.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 99001418 Lamb Creek School

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3
- openings/bays: 3
- features: 2.5
- materials/color: 4
- footprint fit: 3
- mean: 3.1

## Verdict
FAIL

## Largest discrepancy
Gable-front door between flank windows does not read (steps to blank wall), roof is overscaled in front rotation, and south five-sash bank/rear addition/walkway/shed are compressed.

## footprintProblem
true — Merged with rear addition/shed (361 m2), named Priest Lake Public Library convergence; footprint capped at 3.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 4
- footprint fit: 3
- mean: 3.5

## Verdict
PASS

## Largest discrepancy
Gable-front door between flank sash with seated steps, south sash bank and seated rear addition/walkway/shed now read vs stage-3 with no regression; roof still dominates the front rotation.

## footprintProblem
true — Merged with rear addition/shed (361 m2), named Priest Lake Public Library convergence; footprint capped at 3.
