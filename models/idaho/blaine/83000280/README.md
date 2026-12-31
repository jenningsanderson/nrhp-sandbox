---
nrhp_ref: '83000280'
name: Greenhow and Rumsey Store Building
state: idaho
county: blaine
city: Ketchum
address: Main Ave.
gers_id: 0d89ef17-a90f-4f52-b90e-b0533207bfd1
overture_version: 1
status: held
held_reason: held pending review
lon: -114.36392105
lat: 43.68002965
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000280
sculpt: sculpt.py
anchor:
  lon: -114.36392105
  lat: 43.68002965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000068f3ee7e4b975cc02695df5806d74540ede3b21b47975cc0653e7b890cd745401671958249975cc08d3bef1010d7454008cbd8d04d975cc0cb0f5ce509d7454068f3ee7e4b975cc02695df5806d74540
  bbox:
  - -114.3641245
  - 43.6798812
  - -114.3637151
  - 43.6801778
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

# 83000280 — Greenhow and Rumsey Store Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story Romanesque Revival brick store, three-bay front with round-arched openings and stone moldings, outset brick panel/stepped corbel table/denticulated cornice, gently sloping flat roof, curved brick parapet joining taller front wall on southeast side, rear sash windows high, interior brick chimney. Photos: historic post-office view and 1983 view from east.

## Match decision

Point-in-footprint score 90 area 497m2 30.0x16.8m; rejected Whiskey Jacques footprint adjacent NW (name evidence). Party wall NW side - side windows only SE/rear as documented.
Confidence: high. Candidate score 90.0, dist 0.0m,
area 496.8m2, Overture height None.
Anchor = footprint ring vertex-mean (-114.36392105, 43.68002965), never the NRHP point
(-114.36390249699997, 43.67999054100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 44°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 5.6 m / total 6.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.3, 0.26, 0.24, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Judge reviews

# Independent judge — stage-3 — 83000280 Greenhow and Rumsey Store Building

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 4
- footprint fit: 4.5
- mean: 3.8

## Verdict
PASS

## Largest discrepancy
Curved parapet/stepped corbel/denticulated cornice are only suggested and rear high sash sparse.

## footprintProblem
false — Point-in-footprint; Whiskey Jacques neighbour correctly rejected by name. Identity verified.
