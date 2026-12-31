---
nrhp_ref: '99000418'
name: Settlement School
state: idaho
county: bonner
city: Priest River
address: Settlement Rd., 0.5 E of jct. with E. Side Rd.
gers_id: 32457f92-c52b-4507-92c7-819adbda69ad
overture_version: 2
status: held
held_reason: held pending review
lon: -116.8745388125
lat: 48.181999225
eave_height_m: 5.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000418
sculpt: sculpt.py
anchor:
  lon: -116.8745388125
  lat: 48.181999225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fea5fbeff7375dc09e7f16a64a174840d59fb3bbf6375dc06f7143424a174840d09d60fff5375dc0492d944c4e1748400906c6b0f9375dc07e54c37e4f174840928a1068fa375dc0680af8904b1748406fb7c94df9375dc0097888354b174840b0a6576ff9375dc021d4fb7c4a174840f8b7150cf8375dc07b4d0f0a4a174840fea5fbeff7375dc09e7f16a64a174840
  bbox:
  - -116.8746586
  - 48.181947
  - -116.8743895
  - 48.1821135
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

# 99000418 — Settlement School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story Classical Revival school on tall raised basement, symmetrical facade, outset gabled entry bay with round-arched entry and round pediment window, hollow clay tile walls with stucco quoins/lintels, hipped metal roof wide boxed eaves, banks of six multipaned windows with transoms on east/west sides, basement windows below. Photos: views NE and NW.

## Match decision

Point-in-footprint score 90, area 253m2; outhouses (NumCBldg 3) not modelled. Rejected distant unnamed blocks.
Confidence: high. Candidate score 90.0, dist 0.0m,
area 253.2m2, Overture height 5.8556108474731445.
Anchor = footprint ring vertex-mean (-116.8745388125, 48.181999225), never the NRHP point
(-116.87457628599998, 48.18201782800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -14°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 5.4 m / total 7.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.62, 0.42, 0.34, 1], roof [0.45, 0.42, 0.4, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Judge reviews

# Independent judge — stage-3 — 99000418 Settlement School

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 4
- openings/bays: 3
- features: 3.5
- materials/color: 3.5
- footprint fit: 4.5
- mean: 3.7

## Verdict
PASS

## Largest discrepancy
Banks of six multipaned side windows are reduced and the round-arched entry/pediment window geometry is messy in rotation.

## footprintProblem
false — Point-in-footprint, area convergence; identity verified.
