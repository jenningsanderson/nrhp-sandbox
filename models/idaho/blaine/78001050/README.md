---
nrhp_ref: '78001050'
name: Blaine County Courthouse
state: idaho
county: blaine
city: Hailey
address: 1st and Croy Sts.
gers_id: a25e8be7-8366-45ff-8260-854ac766f08c
overture_version: 2
status: held
held_reason: held pending review
lon: -114.31273965
lat: 43.5190238625
eave_height_m: 9.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001050
sculpt: sculpt.py
anchor:
  lon: -114.31273965
  lat: 43.5190238625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000b04a67801945cc0b6ea84e16dc24540f88fe0a103945cc0899bae8273c245409eb70c9304945cc0a8fc10c072c245405d0d9aa704945cc0dde1c0f572c245400ef1b4a107945cc02095078e70c2454074d99e0f05945cc059ac3cdc69c24540e13c410702945cc0a5b3dd4e6cc24540cf728f5b02945cc0f8c5a52a6dc245400b04a67801945cc0b6ea84e16dc24540
  bbox:
  - -114.3129658
  - 43.5188556
  - -114.3125898
  - 43.5191501
publishable: false
footprint_problem: unsure-match
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001050 — Blaine County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick Italianate courthouse on raised cutstone basement, hipped metal roof with front gablet, tall sash windows with pedimented lintels, entrance porch with columns/balcony on northeast front, stone foundation. Photo: front from northeast.

## Match decision

Top candidate score 37.4 at 2.6m area 550m2 height 10.4m matching two-story-plus-basement courthouse; rejected 1237m2 low annex block 9.1m away (modern addition scale/height 4.8m). Margin small - size/height convergence recorded.
Confidence: medium-high. Candidate score 37.4, dist 2.6m,
area 550.5m2, Overture height 10.380830764770508.
Anchor = footprint ring vertex-mean (-114.31273965, 43.5190238625), never the NRHP point
(-114.31259236599999, 43.51893274300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 9.2 m / total 12.0 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.62, 0.63, 0.65, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Judge reviews

# Independent judge — stage-3 — 78001050 Blaine County Courthouse

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3
- materials/color: 4
- footprint fit: 4
- mean: 3.5

## Verdict
PASS

## Largest discrepancy
Tall pedimented-lintel sash are sparse on side/rear elevations and entrance porch/balcony is schematic; front gablet weak.

## footprintProblem
false — Size/height convergence (550 m2, 10.4 m) over low annex; identity plausible, small margin noted.
