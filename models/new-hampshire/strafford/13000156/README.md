---
nrhp_ref: 13000156
name: Woodbury Mill
state: new-hampshire
county: strafford
city: Dover
address: 1 Dover St.
gers_id: d612cfd9-a2c6-47cb-a696-e2e74e00c2df
overture_version: 2
status: finished
held_reason: null
lon: -70.874010975
lat: 43.202127675
eave_height_m: 17.0
total_height_m: 21.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000156
sculpt: sculpt.py
anchor:
  lon: -70.874010975
  lat: 43.202127675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002856574ff7b751c0816154ade0994540a5773b0cf7b751c09be3dc26dc994540e8555348e8b751c088fce9f5dd994540a1d4038be8b751c0033a387de29945402856574ff7b751c0816154ade0994540
  bbox:
  - -70.8744696
  - 43.202031
  - -70.8735524
  - 43.2022244
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 6e922b28-899d-42de-af6d-4ce3d3a2c0f5
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000156 — Woodbury Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

1885 shoe factory, five stories red brick, granite foundation, rectangular 29 bays wide x 5 deep, segmental-arched windows between brick piers (12/12 sash, ground floor infilled/boarded in photo), low-pitched rubber-membrane roof, deep overhanging eaves with wide-set wooden brackets over brick corbelling, central firewall projecting ~4 ft above roof, square cupola removed, entries flanking party wall on Dover St facade, 1885 date block on Park St (west) elevation, tall square brick boiler chimneystack ~10 ft above roof at rear ell (ell itself outside footprint). Photo in Text PDF viewed; Photos PDF not digitized.

## Match decision

Top candidate score 35.3, dist 4.7 m, area 1115.5 m2, OSM+ML; 73.4x15.3 m rectangle = main block only (boiler ell/additions not in footprint, chimney placed at rear edge). Confident.
Chosen GERS `d612cfd9-a2c6-47cb-a696-e2e74e00c2df` v2, score 35.3, dist 4.7 m,
area 1115.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-70.874010975, 43.202127675), never the NRHP point
(-70.87415549999997, 43.20223101700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 4.8°),
   roof/tower/cupola massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, buttresses, chimneys, porch/steps, crosses
   as documented; lettering not modelled.

Heights eave 17.0 m / total 21.5 m. Eave 17.0 = five mill floors; ridge 18.6 low pitch; total 21.5 = boiler stack ~10 ft above roof.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 13000156 Woodbury Mill
Judge agent: separate judge
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Boiler ell is outside footprint and stack is relocated to rear centre; model ell or flag stack position, and give entries steps/ground-level doors.
footprintProblem: fragment
Five-storey red-brick block, low gable, central firewall, corbelling, brackets and date block match nomination.
29x5 segmental-arch bay rhythm is exact and regular on long and end elevations.
Ground-floor windows are shown glazed though photo shows infill/boarded openings.
Footprint is main block only; missing ell makes chimney placement and completeness the main weakness.
