---
nrhp_ref: '86002153'
name: Dover Church
state: idaho
county: bonner
city: Dover
address: Washington between Third and Fourth
gers_id: 048dc495-2420-4939-930c-05db5e765ef3
overture_version: 4
status: held
held_reason: held pending review
lon: -116.6060521875
lat: 48.248151375
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002153
sculpt: sculpt.py
anchor:
  lon: -116.6060521875
  lat: 48.248151375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c7e18222cc265dc01bc3f759c01f484088ed9348c7265dc0567f8461c01f4840a64b5a4cc7265dc04807dad3c41f4840dba09ba2c8265dc01e882cd2c41f48407c8159a1c8265dc07216f6b4c31f4840f2dc312bca265dc0b4d771b2c31f4840879c082cca265dc06049a8cfc41f4840e53f4926cc265dc00c4b4dccc41f4840c7e18222cc265dc01bc3f759c01f4840
  bbox:
  - -116.6062103
  - 48.2480576
  - -116.6059133
  - 48.2481942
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

# 86002153 — Dover Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story frame H-plan church (built as summer cottage), moderately pitched hip roof, main ridge higher than ells, entry belfry with wide hip roof over louvered vents, cedar-bark vertical wall finish, unpeeled cedar pole brackets, multi-paned casements in pairs and 6/6 sash, double front entry under later shed roof. Photo: looking southeast, belfry left of center.

## Match decision

Top candidate score 38.3 at 1.7m, area 303m2, H/notched outline 21.9x15.0m matching H-plan; rejected small unnamed blocks 18-22m away.
Confidence: high. Candidate score 38.3, dist 1.7m,
area 303.2m2, Overture height 5.189939022064209.
Anchor = footprint ring vertex-mean (-116.6060521875, 48.248151375), never the NRHP point
(-116.60601842299997, 48.248177087000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 3.2 m / total 5.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.35, 0.27, 0.2, 1], roof [0.3, 0.28, 0.26, 1], accent [0.85, 0.8, 0.7, 1], texture shingle.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Judge reviews

# Independent judge — stage-3 — 86002153 Dover Church

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3.5
- materials/color: 4
- footprint fit: 4.5
- mean: 3.7

## Verdict
PASS

## Largest discrepancy
Side fenestration is sparser than the paired casements/6-6 sash in the photo, and belfry louvering is only suggested.

## footprintProblem
false — H/notched outline at 1.7 m matches H-plan; identity verified.
