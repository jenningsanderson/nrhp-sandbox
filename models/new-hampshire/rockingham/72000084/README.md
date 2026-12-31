---
nrhp_ref: 72000084
name: Jones, John Paul, House
state: new-hampshire
county: rockingham
city: Portsmouth
address: Middle and State Sts.
gers_id: 1dce00a5-c559-4e56-85d6-d04f29a3ce3d
overture_version: 2
status: finished
lon: -70.760290956
lat: 43.075241822
eave_height_m: 7.0
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000084
sculpt: sculpt.py
anchor:
  lon: -70.760290956
  lat: 43.075241822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000fdce4076a8b051c0cbea67fba189454037b00bf5aab051c07e95d7a5a18945407f4864c4aab051c08bd9379c9e8945409e7e5017a9b051c0a97c19d69e894540ce3637a6a7b051c0d229d9fb9e894540754af6bea7b051c06ccec133a1894540286ecb36a6b051c0b9db9a19a28945403904334ba7b051c06abc19daa589454020466348a9b051c0e1687d80a4894540fdce4076a8b051c0cbea67fba1894540
  bbox:
  - -70.7604344
  - 43.0751529
  - -70.7601449
  - 43.0753739
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000084 — Jones, John Paul, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1758 large rectangular 2.5-story wood Georgian house, gambrel roof, two interior chimneys, five bays wide/two deep, center south door with segmental pediment, first-floor windows triangular pediments, center hall; two-story frame wing added early 19th c. at northeast corner. Photo 1971: white clapboard, dark shutters, gambrel gable end with 2+2+1 windows and tall brick chimney, 2-story wing behind left with hip roof.

## Match decision

confident: top candidate score 73.7, dist 0.5 m, area 292.0 m2, margin over next (25.5). Outline main block u -11.7..4.8, v -9.8..1.5 plus NE wing to u 11.9, v 14.6, matching text wing.
Chosen GERS `1dce00a5-c559-4e56-85d6-d04f29a3ce3d` v2, score 73.7, dist 0.5 m, area 292.0 m².
Anchor = footprint ring vertex-mean (-70.760290956, 43.075241822), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 0°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, portico/steps, pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: true gambrel profile (steep lower / shallow upper slopes, break at 9.0m both sides) replacing steep gable + eave slabs, three glazed front dormers added, wing fenestrated on other faces, triangular window pediments, chimneys brick. Awaiting re-judge.

Heights eave 7.0 m / total 10.3 m. Eave 7.0m/gambrel ridge 10.3m from 2.5-story form + photo; wing eave 6.2m; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged in match decision.

## Judge reviews

# Judge review — 72000084 Jones, John Paul, House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Build a true gambrel profile and add the three front dormers visible in the nomination photo
footprintProblem: none
2.5-story 5x2-bay main block plus northeast 2-story wing matches footprint outline and text massing.
Roof is a steep gable with shed slabs at the eaves, not a gambrel; the photo's three front dormers are missing entirely.
Center door segmental pediment and first-floor triangular pediments are slabs; east gable attic windows (2+1) are modeled.
Wing is a bulky prism with windows on one face only and an offset hip roof.
White clapboard/dark roof correct; accent-black chimneys should be brick. Match confident, footprint fit good.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Align the three front dormers with the facade bays (only the center dormer sits over a bay) and refine the offset wing hip roof
footprintProblem: none
True gambrel profile with break on both slopes, three glazed front dormers, wing fenestrated on its other faces, triangular window pediments and brick chimneys fix the prior largest discrepancy.
Improvement vs prior mean 3.20; regression check mostly clean — openings stay regular, dormer/bay misalignment is the one new rhythm flaw.
Confident footprint fit remains good; door segmental pediment is still a slab.
