---
nrhp_ref: 83004042
name: Learned, Benjamin, House
state: new-hampshire
county: cheshire
city: Dublin
address: Upper Jaffrey Rd.
gers_id: 42d94948-3176-4f25-b806-8df9925faa99
overture_version: 4
status: finished
lon: -72.05998514999999
lat: 42.89612855
eave_height_m: 3.0
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004042
sculpt: sculpt.py
anchor:
  lon: -72.05998514999999
  lat: 42.89612855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f1f67bbdd60352c014252191b67245400e21f829d80352c091048651b572454080c86cdad60352c0f81d1e1db2724540639ef06dd50352c07b3eb95cb3724540f1f67bbdd60352c014252191b6724540
  bbox:
  - -72.0600686
  - 42.8960606
  - -72.0599017
  - 42.8961965
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 83004042 — Learned, Benjamin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1767-70 1.5-story 5-bay Cape farmhouse, 9/6 windows, double shed dormers (8/8, c.1900), aluminum siding 1979, small 1-story ell on east end (not in footprint, omitted), original fireplaces. Photo 1 viewed: white clapboard, grey gable roof, two wide shed dormers each paired sash, central door with sidelights, two brick chimneys, ell right/east.

## Match decision

Chosen 42d94948 v4 score31.3 dist8.7m area102.7m2 (12.6x8.2m rectangle = main Cape block); nearest by far, next 39.6m 277m2 rejected as oversize/other farmstead building. Assumptive identity_held: score<34, no road/name evidence in candidate, but <=25m nearest with size/form convergence.
Anchor = footprint ring vertex-mean (-72.05998514999999, 42.89612855), never the NRHP point [-72.05980484999998, 42.89613357600007].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands, porch columns/deck, shutters/steps as documented.

Eave 3.0m/total 6.2m from 1.5-story Cape form + photo proportion; Overture height 3.35m not used as ridge. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.40): 1-storey east ell added per photo (outside main-block footprint, fragment documented, set back from front), chimneys slimmed (0.85->0.65/0.6m), roof pitch softened total 6.2->5.9m. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004042 Learned, Benjamin, House
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Omitted 1-story east ell visible in photo; add it (or document footprint exclusion) and soften oversized brick chimneys.
footprintProblem: fragment
Text/photo: 1.5-story 5-bay Cape, 9/6 sash, paired wide shed dormers, central door, east ell. Model gets 5-bay rhythm, paired dormer sash and white/grey/brick palette, regular windows. Roof pitch/total height reads steep in render and chimneys oversized; ell absence breaks silhouette. Match 8.7m nearest with size convergence is plausible but assumptive, footprint is main block only.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: East ell sits outside main-block footprint (fragment); verify ell extent against footprint/imagery.
footprintProblem: fragment
Photo-documented 1-storey east ell added set back from front, chimneys slimmed and roof pitch softened, while regular five-bay Cape rhythm and paired shed-dormer sash retained. No window/silhouette regression. Improvement from prior 3.40 and passes; footprint remains fragment because ell is outside matched outline.
