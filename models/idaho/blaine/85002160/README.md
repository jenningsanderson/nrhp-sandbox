---
nrhp_ref: '85002160'
name: Werthheimer Building
state: idaho
county: blaine
city: Hailey
address: 101 S. Main St.
gers_id: ff9143d7-63fb-492a-93db-2d059f7845d8
overture_version: 1
status: held
held_reason: held pending review
lon: -114.315588925
lat: 43.5193502
eave_height_m: 5.0
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002160
sculpt: sculpt.py
anchor:
  lon: -114.315588925
  lat: 43.5193502
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000015e63dce34945cc0c97eccbd76c24540facacd812f945cc09d91521a7bc24540cf5f8d5830945cc037363b527dc24540f6c9f6c635945cc0f8109e1a79c2454015e63dce34945cc0c97eccbd76c24540
  bbox:
  - -114.3157823
  - 43.5192487
  - -114.3153996
  - 43.5194495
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

# 85002160 — Werthheimer Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1889 one-story brick commercial building, rectangular, flat roof, about 30ft wide originally 60ft long extended 37ft rear 1906-07, one-bay storefront central recessed double entry flanked plate glass and iron columns, Mesker iron cornice on parapet, Bullion St north facade segmental-arch windows and rear double door. Photos: NE storefront, NW long side.

## Match decision

Top candidate score 38.9 at 1.1m, 30.0x9.0m matching documented 97ft length x 30ft width (29.6x9.1m) exact convergence.
Confidence: high. Candidate score 38.9, dist 1.1m,
area 268.8m2, Overture height None.
Anchor = footprint ring vertex-mean (-114.315588925, 43.5193502), never the NRHP point
(-114.31547696599995, 43.519450738000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 5.0 m / total 5.7 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.3, 0.26, 0.24, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Judge reviews

# Independent judge — stage-3 — 85002160 Werthheimer Building

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 4
- openings/bays: 3
- features: 3.5
- materials/color: 4
- footprint fit: 4.5
- mean: 3.8

## Verdict
PASS

## Largest discrepancy
Storefront plate glass/iron columns and Mesker cornice are suggested rather than crisp; Bullion St segmental-arch windows sparse.

## footprintProblem
false — Exact dimension convergence 30.0x9.0 m vs documented 97x30 ft at 1.1 m; identity verified.
