---
nrhp_ref: 83004047
name: Martin, Micajah, Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Old Peterborough Rd.
gers_id: c896b8c8-aefe-4f95-adbe-529807e98f19
overture_version: 4
status: finished
lon: -72.0116911
lat: 42.895524566666666
eave_height_m: 3.1
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004047
sculpt: sculpt.py
anchor:
  lon: -72.0116911
  lat: 42.895524566666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008b057415c10052c074df20109e7245407b5e3b62be0052c08b4f01309e7245402777e970be0052c09cf639e3a0724540f2a5a613bf0052c0603aaddba0724540eca0b71dbf0052c0890f47b2a27245403219332ec10052c0ad5bf399a27245408b057415c10052c074df20109e724540
  bbox:
  - -72.0117908
  - 42.8954487
  - -72.0116201
  - 42.8955901
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 83004047 — Martin, Micajah, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

c.1802 1.5-story central-chimney Cape, 5-bay facade tall narrow 9/6 windows, central doorway with sidelights, very narrow clapboarding, later pair of double-casement dormers on house and 1.5-story rear ell; two barns + shed east courtyard (not modelled). Photo 1 viewed: white house left, dark roof, two gabled dormers, large central chimney, dark shutters, rear ell right.

## Match decision

Chosen c896b8c8 v4 score17.4 dist22.6m area183.9m2; L-plan 13.4x9.1m main block (u-7.9..5.5,v-8.1..1.0) + rear ell (u-7.9..2.4,v1.0..7.2) exactly matches house+rear-ell description; next candidate 68m. Assumptive identity_held: <=25m nearest, form convergence, no road/name evidence.
Anchor = footprint ring vertex-mean (-72.0116911, 42.895524566666666), never the NRHP point [-72.01181438599997, 42.89579081000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands, porch columns/deck, shutters/steps as documented.

Eave 3.1m/total 6.6m (ell 2.9/5.6m) from 1.5-story Cape form + photo; chimney to 7.5m. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83004047 Martin, Micajah, Farm
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Central chimney rendered near-black/green accent instead of brick/grey; recolor chimney and refine double-casement dormers.
footprintProblem: none
Text/photo: 1.5-story central-chimney Cape, 5-bay tall narrow 9/6 facade, sidelighted central door, pair of dormers, 1.5-story rear ell. L-plan footprint, bay rhythm, dormers, ell and large central chimney all converge; windows regular. Chimney/shutter accent is near-black, dormers are generic gabled rather than double-casement, roof steep. Assumptive at 22.6m but L-form match is strong evidence.
