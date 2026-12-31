---
nrhp_ref: '83002082'
name: First United Methodist Church
state: oklahoma
county: cotton
city: Walters
address: 202 E. Oklahoma
gers_id: 0e9f04b0-6f71-4575-8d98-cfc3a7d580ef
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 2.8, verdict HELD); ships with quality
  noted, iteration continues; awaiting judge; identity_held assumptive match (score
  19.2, 20.8m, merged sanctuary+1960 education wing footprint)
lon: -98.30717729
lat: 34.35977929
eave_height_m: 7.4
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002082
sculpt: sculpt.py
anchor:
  lon: -98.30717729
  lat: 34.35977929
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000008ca03193a89358c0b54fc763062e4140465c001aa59358c0e5d3635b062e4140465c001aa59358c0747d1f0e122e414051888043a89358c0747d1f0e122e41409c6f44f7ac9358c0747d1f0e122e41409c6f44f7ac9358c0ac8e1ce90c2e41408ca03193a89358c0ac8e1ce90c2e41408ca03193a89358c0b54fc763062e4140
  bbox:
  - -98.307432
  - 34.359569
  - -98.306952
  - 34.359926
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; below judge pass bar (mean 2.8, verdict HELD); ships with
    quality noted, iteration continues; awaiting judge; identity_held assumptive match
    (score 19.2, 20.8m, merged sanctuary+1960 education wing footprint)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002082 — First United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): enlarged arched stained-glass sanctuary bays (blue accent), taller octagonal dome drum with two windows/side, gablets aligned over windows, curved NW entrance canopy on four proud square pillars with arched entry/steps, education wing subordinated; addressing judge largest discrepancy (absent arched fenestration, unreadable NW entrance). Merged-footprint/identity_held unchanged.
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 two-story handmade-brick Romanesque Revival church, arched stained-glass windows N/S/W with triple rowlock arches, gabled roof over each large window, central octagonal dome (two windows per side, brick parapet), NW-corner curved entrance with four square brick pillars, east Sunday-school rooms hipped green-shingle roof; 1960 one-story concrete-block education/fellowship building beside sanctuary. Photos 1-2 viewed (SE main entrance, NE/south elevation).

## Match decision

Chosen GERS `0e9f04b0-6f71-4575-8d98-cfc3a7d580ef` v4, score 19.2, dist 20.8 m,
area 1195.1 m², sources Microsoft ML Buildings. ASSUMPTIVE identity_held: nearest 20.8m score 19.2 (<=25m, SE corner Oklahoma/Third per nomination, point at NW intersection), margin 16.0; 44.1x39.5m L footprint is merged sanctuary (west) + education wing (east/south), modelled as such with sanctuary dominant.
Anchor = footprint ring vertex-mean (-98.30717729, 34.35977929), never the NRHP point
(-98.30763174599997, 34.359679768000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 7.4 m / total 14.2 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.52, 0.3, 0.24],
roof [0.3, 0.34, 0.32], accent [0.2, 0.28, 0.38], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 83002082 First United Methodist Church

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: documented arched stained-glass fenestration is largely absent: sanctuary walls read blank and the curved NW entrance with four square pillars does not read
footprintProblem: merged

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-83002082.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Central dome and merged sanctuary-plus-1960-education-wing massing are recognizable, but the dome is a low faceted cone rather than the round octagonal dome with two windows per side, sanctuary roof planes intersect messily, and the low education wing dominates the foreground. Identity remains assumptive (score 19.2, 20.8 m). Regression/detail: no window regularity to regress from—arched bays, triple rowlock arches, gablets over large windows and brick parapet need adding without inventing extra openings.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged sanctuary+education footprint and low faceted cone dome vs round octagonal dome; curved NW entrance with four square pillars still does not read
footprintProblem: merged
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Blue arched stained glass and dome windows now present, education-wing openings added. Regression vs stage-3: arches regular, no extra openings invented; identity remains assumptive.
