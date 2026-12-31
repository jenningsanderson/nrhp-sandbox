---
nrhp_ref: '91001718'
name: Hotel Charbonneau
state: idaho
county: bonner
city: Priest River
address: 207 Wisconsin St.
gers_id: 9ac1f805-bdd2-4c49-b9bd-657a9ae532ed
overture_version: 4
status: finished
held_reason: null
lon: -116.909011175
lat: 48.1792307
eave_height_m: 9.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001718.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001718.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001718
sculpt: sculpt.py
anchor:
  lon: -116.909011175
  lat: 48.1792307
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000024c3e0502e3a5dc07156444df416484024c3e0502e3a5dc0e4d5de4cf116484084447f0d2d3a5dc0e4d5de4cf116484084447f0d2d3a5dc073f22213f0164840d698c6e52e3a5dc073f22213f0164840d698c6e52e3a5dc015c20f73ee16484055b2adb02a3a5dc015c20f73ee16484055b2adb02a3a5dc07156444df416484024c3e0502e3a5dc07156444df4164840
  bbox:
  - -116.9091124
  - 48.1791519
  - -116.9088556
  - 48.1793305
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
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

# 91001718 — Hotel Charbonneau

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story 27-room hotel, irregular U plan: 1912 stucco L-shaped original (50x50ft facade/north extension, 30ft remaining depth) + 1920 brick south addition 18x60ft, flat built-up roofs, single-story full-width wooden porch on four boxed posts, recessed double entry, regular sash windows both upper floors. Photos: facade/north wall looking southwest; facade looking west, brick addition at left.

## Match decision

Nearest candidate 7.7m (score 32.3, below 34) on Wisconsin St frontage, U-shaped 19.7x19.1m outline area 315m2 matching documented U plan; assumptive flag. Rejected small blocks east across street.
Confidence: medium-high (assumptive, plan convergence). Candidate score 32.3, dist 7.7m,
area 315.1m2, Overture height 7.114217758178711.
Anchor = footprint ring vertex-mean (-116.909011175, 48.1792307), never the NRHP point
(-116.90875164199997, 48.179260492000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 90°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 9.6 m / total 10.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.78, 0.74, 0.68, 1], roof [0.35, 0.33, 0.3, 1], accent [0.85, 0.8, 0.7, 1], texture stucco.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Sash density restored: nine-bay regular rhythm on both upper front floors and matching side/inner-U/rear sash (plain dark sash, wall baseColorFactor); 1912 stucco block in light trim vs 1920 brick addition in brick-textured wall so the two phases read apart; floor bands added; porch rebuilt on four boxed posts with seated deck/beam; chimney capped at documented total. Openings offset from model centre.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 91001718 Hotel Charbonneau

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 2.5
- features: 3
- materials/color: 3
- footprint fit: 3
- mean: 3.0

## Verdict
FAIL

## Largest discrepancy
Upper floors show only a handful of sash against the photo's regular multi-bay rhythm; stucco 1912 block and brick 1920 addition are materially undifferentiated.

## footprintProblem
true — Assumptive (score 32.3, 7.7 m): U-plan convergence is plausible, footprint capped at 3.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 4
- features: 3.5
- materials/color: 3.5
- footprint fit: 3
- mean: 3.5

## Verdict
PASS

## Largest discrepancy
Regular upper sash rhythm, seated porch and stucco-vs-brick phase split now read vs stage-3 with no regression; remaining gap is schematic inner-U/rear fenestration and flat-roof parapet detail.

## footprintProblem
true — Assumptive (score 32.3, 7.7 m): U-plan convergence is plausible, footprint capped at 3.
