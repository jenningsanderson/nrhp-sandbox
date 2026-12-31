---
nrhp_ref: '92001142'
name: Springer, Charles, Tavern
state: delaware
county: new_castle
city: Wilmington
address: 4921 Lancaster Pike, Christiana Hundred
gers_id: 1d26370c-3a55-4e8c-a89d-ace9e6fcf295
overture_version: 1
status: finished
lon: -75.62027522222223
lat: 39.76173563333334
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001142
anchor:
  lon: -75.62027522222223
  lat: 39.76173563333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a43094b8b3e752c0fa2bbf677fe143401c9540efb2e752c0258392b87de14340058a58c4b0e752c0fa111a1c80e1434052dc4ce0b1e752c011621d7d82e143402ebeb21cb2e752c02343d83a82e143403f9cd1a0b2e752c08ecbb8a981e143405135d5eeb2e752c0acb6515381e143408d7e349cb2e752c06b0f7ba180e14340a43094b8b3e752c0fa2bbf677fe14340
  bbox:
  - -75.6203443
  - 39.7616492
  - -75.620164
  - 39.7617947
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001142 — Springer, Charles, Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two-story four-bay tavern in phases 1750-1850: c.1750 two-story two-bay log section (16x18 ft, exposed log south facade, weatherboard east endwall), 1780 two-story two-bay uncoursed fieldstone section against its west endwall (datestone 'C.S. 1780', garrett window in west gable), log section later raised to match, one-and-a-half-story stone lean-to on rear (north) wall of log section ~15 ft deep with center rear door and pedimented porch; continuous side-gable asphalt roof, molded box cornice with partial returns, chimneys at log west endwall and stone southwest corner, full-facade open porch on five square posts with shed roof, enclosed porch on east endwall, 2-over-2 windows with panelled (1st) / louvered (2nd) shutters (Sec.7 pp.1-10). Photos pp.1,3,5,7,9,11: stone west + log east facade under full porch, rear lean-to, west stone gable, east weatherboard gable over enclosed porch. Barn/springhouse ruins and mile marker contributing but separate, not modelled.

## Match decision

Top candidate name 'Charles Springer Tavern', score 44.5, dist 11.8 m, 118.4 m2; second candidate (356.5 m2, score 32.5) is a merged complex including outbuildings north and was rejected. Frame u=35.4deg (NE): main u-7.06..6.89 x v-6.74..0.27 (13.95x7.0 m; stone west half, log east half), lean-to u0.06..6.82 x v0.27..3.17 behind log section (footprint depth 2.9 m vs text ~4.6 m). Full porch modelled outside footprint per text/photos. Identity confident. Chosen GERS 1d26370c-3a55-4e8c-a89d-ace9e6fcf295 v1,
score 44.5, dist 11.8 m, area 118.4 m2,
Overture name 'Charles Springer Tavern', height None, sources ['OpenStreetMap'],
evidence ['dist 11.8m', "name-sim 0.65 'Charles Springer Tavern'"]. NRHP point [-75.62013935099998, 39.76187274100005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.62027522222223, 39.76173563333334), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands and
   documented features; lettering not modelled.

Heights: eave 5.6 m, total 9.0 m. Eave 5.6 m, ridge 8.1 m, chimney tops 9.0 m from Photos pp.1-11 proportions; no Overture height. Lean-to rear wall 3.6 m (one-and-a-half story).
Uncertainties: Lean-to depth in footprint shallower than text; enclosed east porch absorbed into log-section length. Log texture shown by horizontal accent bands on south facade only, per text (only facade log wall exposed).

## Judge reviews

# Judge NJ31 — 92001142 Charles Springer Tavern (separate critical judge, did not sculpt)
Final scores: 4.0/3.5/4.0/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Stone west and log east sections share one pale stone wall material, so the phase/material boundary relies only on very regular dark log-course stripes; documented shutters are missing.
footprintProblem: too-small
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Massing 4.0 — continuous side-gable roof over two-story four-bay stone+log main, rear lean-to behind log section and full-facade porch match photos. Openings 3.5 — four bays both floors, two front doors, west garrett/first-floor windows, east enclosed-porch glazing and lean-to centre door; shutters missing. Features 4.0 — five-post porch, box cornice, datestone, log courses, rear pedimented porch and both chimneys present. Materials 3.5 — stone texture/palette, brown log accent and asphalt-gray roof broadly right, boundary weakness above. Footprint 3.5 — main 13.95x7.0 m roots well; lean-to depth 2.9 m is shallower than text c.15 ft and enclosed east porch is absorbed into main length. Regularity/silhouette: bays and porch rhythm regular, chimney/porch silhouette correct.
Identity: Confident — Overture name 'Charles Springer Tavern', rejected larger merged candidate, stone/log/lean-to/porch form converges with nomination photos.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
