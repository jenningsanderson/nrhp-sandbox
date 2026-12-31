---
nrhp_ref: '78001062'
name: Roberts, Morris, Store
state: idaho
county: gooding
city: Hagerman
address: Off U.S. 30
gers_id: 28cc82bf-2a45-4461-adbb-8389c7d7547f
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity unproven: candidate ~149m from NRHP point, needs human/map
  decision; footprint kept, documented in README'
lon: -114.89777811666666
lat: 42.811401499999995
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001062
sculpt: sculpt.py
anchor:
  lon: -114.89777811666666
  lat: 42.811401499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000c772e8c74b95cc03d9f5caed9674540dcf2919474b95cc0d13e56f0db674540667d14bf73b95cc0783b0cf7db674540cbb84ec873b95cc0643a747ade674540d557fc4b77b95cc0a0c8ee5dde674540d540f33977b95cc0202a8d98d96745400c772e8c74b95cc03d9f5caed9674540
  bbox:
  - -114.8979063
  - 42.811328
  - -114.8976896
  - 42.811477
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 1.0
  footprint_fit: 1.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity unproven: candidate ~149m from NRHP point,
    needs human/map decision; footprint kept, documented in README'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001062 — Roberts, Morris, Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story basaltic lava-rock store facing south, two stores (west 1892, east bank 1905), Mesker Bros galvanized-iron front, corrugated-tin shed porch, inset double-door entries with side windows and iron pilasters, plate glass with transoms and wood panels below, pressed-tin false front with differing cornices, urn finials, central rectangular false front covering gable peak, gabled roof, 3ft walls. Photo viewed from southeast.

## Match decision

Chosen 28cc82bf v4 score24.5 dist15.5m area250.3m2 17.7x16.5m, assumptive flagged: size converges with two-store front in photo. REJECTED nearest 0cb25663 (113.6m2, 8.3m wide = single bay, too narrow for documented two stores) and 11c90b11 (105.8m2) / 2faba35f (46.8m2) fragments.
Anchor = footprint ring vertex-mean (-114.89777811666666, 42.811401499999995), never the NRHP point
(-114.89950259999995, 42.811839073000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.7x14.0 m block on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.6 m / total 6.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.16, 0.15, 0.14, 1], roof [0.45, 0.43, 0.4, 1], accent [0.85, 0.82, 0.75, 1], texture stone.
Gaps: Identity assumptive by size/nearest cluster; exact porch depth inferred from photo. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix; re-root NOT verified (2026-12-30)
Mesker galvanized-iron front now modelled in light trim/roof greys over the
basalt sides (front panel, iron pilasters, pressed-tin false front, differing
cornices), accent dark glass, invented side-window pairs removed, urn finials
given stems. Re-root check: corrected top candidate f17d592f (score 8.6,
dist 31.4m, 10.1x15.2m, area 153.3m2) does NOT verify — 10.1m south frontage is
a single store, contradicting the documented two-store Mesker front; next
candidates (1b08864c 32.4m irregular/merged, d4cc87b8 34.4m) are likewise
unverified. Per instruction the previous footprint is kept, but honestly: it
lies ~149m from the NRHP point and identity/placement remains unproven — this
needs a human/map decision, not geometry.

## Judge reviews

# Independent judge — 78001062

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity rests on size convergence after rejecting the nearest footprint; chosen outline (score 24.5, 15.5m) is assumptive, so placement/identity is unproven.
footprintProblem: unsure-match

False front, central raised panel, shed porch on columns and two-store door/plate-glass rhythm match the SE photo, but the Mesker galvanized-iron front is modelled as dark basalt wall, side windows are invented regular pairs, and urn finials are crude cones.

## Independent re-judge — stage-5 (2026-12-30)

Independent judge (did not sculpt/fix). Rendered stage-3 vs stage-5
(pipeline/render_gltf_png.py; painter ordering obscures some openings, so
geometry/materials also read from sculpt.py) and compared against Section 7
text + Photos sheet in cache-tranche1-0 and corrected idaho-matches.json.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.
Regression check: Mesker iron front/pilasters/cornices now light over basalt sides, invented side-window pairs removed, urn finials stemmed; front door/plate-glass rhythm regular and documented, false-front/central-panel/porch silhouette matches SE photo. Transoms/wood panels under plate glass still not distinct.
Final scores: 4/3/4/4/1 = 3.20
Verdict: HELD
Largest discrepancy: Footprint identity/placement unproven: kept outline lies ~149m from NRHP point and corrected top candidate is a single-store-width outline contradicting the two-store front.
footprintProblem: unsure-match — identity unproven (~149m), capped at 1 regardless of geometry
