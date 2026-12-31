---
nrhp_ref: '92001412'
name: Mays, James Henry and Ida Owen, House
state: idaho
county: gooding
city: Wendell
address: Along N bank of Snake R., 1.2 mi. W of Niagara Springs
gers_id: 5b69a634-9d4f-4e1e-825d-5ee11668557a
overture_version: 4
status: finished
held_reason: null
lon: -114.697115
lat: 42.66567125
eave_height_m: 3.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001412
sculpt: sculpt.py
anchor:
  lon: -114.697115
  lat: 42.66567125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000051853fc39bac5cc0164ed2fc31554540221b48179bac5cc0f0db10e33555454037c1374d9fac5cc03197546d37554540672b2ff99fac5cc02785798f3355454051853fc39bac5cc0164ed2fc31554540
  bbox:
  - -114.697264
  - 42.665588
  - -114.696966
  - 42.665754
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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
footprint_problem: none
---

# 92001412 — Mays, James Henry and Ida Owen, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1920/1924 1.5-story Bungalow/Craftsman with Classical Revival clustered porch columns, moderately pitched hipped roof with coursed wood shingles, random-coursed uncut basalt foundation/walls, full-length open wrap-around porch south+west (~6 ft, low basalt outer wall capped cement, clusters of 1-3 Tuscan wood columns), full-length enclosed east porch, rectangular 4x2 plan, shed dormers north/east/south (south pair flanking cross gable, each 3 windows casement/awning/casement; east dormer 3 windows; north dormer clapboarded with shuttered window), south and west cross gables clapboarded with diamond single-pane window near apex, north lean-to at west end, south two doors (center main + east to enclosed porch) with double-hung windows, west secondary door flanked by windows, wood lintels/cement sills, white-painted wood with dark brown trim. Photos viewed: SE, NE and W/SW views showing cross gables, diamond windows, clustered columns, basalt porch wall.

## Match decision

Top candidate score 38.5, dist 1.5 m, area 293.2 m2; 21.67x13.5 m outline includes wrap porch and enclosed east porch, modelled inside footprint. Front (south) at +v on footprint long axis (u at 166.1 deg, west at +u). Chosen GERS `5b69a634-9d4f-4e1e-825d-5ee11668557a` v4, score 38.5,
dist 1.5 m, area 293.2 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.697115, 42.66567125), never the NRHP point
(-114.69712178299994, 42.66559562300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.67×13.5 m block(s) on footprint axes
   (u at 166.1°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupola
   as documented; lettering not modelled.

Heights eave 3.6 m / total 6.3 m from nomination form and
photo proportion. Palette wall [0.3, 0.26, 0.23, 1], roof [0.36, 0.3, 0.25, 1], accent [0.92, 0.9, 0.85, 1],
texture stone. Gaps: unseen elevations follow the documented rhythm;
approximations flagged in sculpt.py comments. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Independent judge — 92001412

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
from four azimuths (own z-buffer render; wall texture has no baseColorFactor,
so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE constants) and
compared against Section 7 text and Photos sheet in cache-wave1-additions.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: South/west cross gables are undersized triangular dormer-like forms with disc-approx diamond windows, far less prominent than the clapboard cross gables with diamond panes in the SE/W photos; porch roofs are flat slabs rather than a hipped continuation of the main roof.
footprintProblem: none — 21.67x13.5m/293.2m2 outline at 1.5m, score 38.5, includes wrap porch and enclosed east porch; main-block/porch split inside the rectangle is inferred

1.5-story hipped-roof bungalow massing, full-length south+west open porch with
low basalt wall and clustered columns, enclosed east porch, north lean-to, shed
dormers on north/east/south (south pair flanking cross gable, three windows
each), south two doors + three double-hung windows and west door flanked by
windows all follow Section 7. Dark basalt walls, white-painted wood trim and
brown wood-shingle roof match the photos. Enclosed-porch and north openings are
partly inferred; chimney is wall-material rather than basalt-distinct.
