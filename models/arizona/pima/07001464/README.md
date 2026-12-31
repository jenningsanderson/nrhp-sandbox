---
nrhp_ref: '07001464'
name: Curley School
state: arizona
county: pima
city: Ajo
address: 201 Esperanza School
gers_id: 61bf44e3-471b-4cba-8043-e89737a7e9ac
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: complex merged campus footprint; model is Building
  One only'
lon: -112.86542033
lat: 32.37142321
eave_height_m: 10.5
total_height_m: 19.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001464
sculpt: sculpt.py
anchor:
  lon: -112.86542033
  lat: 32.37142321
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000060d4a4ca66375cc01cba34d99a2f4040821145926a375cc093d629a09a2f4040829e17386a375cc0e0224102902f4040b328eca268375cc0573f36c98f2f4040cb53b18c68375cc0587380608e2f40405b4bb7db64375cc0b686ad34842f4040b7bccd7660375cc0ad7a0aca7e2f40403c93ecc75c375cc044a275f97b2f404078cb7ad65a375cc0bb20c77b7a2f40404a9869fb57375cc027840eba842f404002e3cfa659375cc00f6a1a6f862f4040adc497e45b375cc078f17edc7e2f4040dbdd03745f375cc00b49c1ae812f4040cd3747c263375cc03817da94862f404013094be166375cc02e9276a38f2f40409dad725765375cc0ce5b2b908f2f40408bb5ae8765375cc044b467e0912f4040316711e566375cc00ffdc9ce912f404060d4a4ca66375cc01cba34d99a2f4040
  bbox:
  - -112.8658796
  - 32.3709254
  - -112.864745
  - 32.3719131
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: complex merged campus footprint; model
    is Building One only'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001464 — Curley School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

Curley School Building One (1919, wings 1926-28): three-story Spanish Colonial Revival, textured stucco hollow clay-tile walls, red terra-cotta barrel-tile gable roofs, central east three-pavilion facade, cast-stone frontispiece with double doors/balcony above, bell tower (open belfry/decorated shaft/half-dome cap) above roofline, banks of five large 12/12 windows per classroom on angled north/south wings, west arcade. Section 7 read; Photos PDF fetched, text-led. Campus has 6 components; matched footprint is Building One mass.

## Match decision

Chosen GERS `61bf44e3-471b-4cba-8043-e89737a7e9ac` v2, score 68.7, dist 1.3 m,
area 2248.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 68.7, dist 1.3m, polygon-overlap 1.00, area 2248.0m2, bbox 107x110m (merged campus mass); modelled Building One central pavilion+wings shrunk centred, other campus buildings not modelled. identity_held: complex footprint merges campus buildings; model is Building One only.
Anchor = footprint ring vertex-mean (-112.86542033, 32.37142321), never the NRHP point
(-112.86555737290577, 32.37123658110828).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 64×44 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.88, 0.8, 0.68, 1], roof [0.62, 0.3, 0.2, 1], accent [0.92, 0.88, 0.78, 1], texture stucco —
chosen to read as documented material, not generic tan. Heights eave 10.5 m /
total 16.0 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/3/2/4/2=2.80 HELD): bell tower rebuilt prominent above the central pavilion -- decorated shaft with trim band, open belfry with corner columns and a large dark arch on each face, entablature, half-dome drum+cone cap and finial (total 19.4 m; documented starburst sphere was removed, so finial only). Accent changed from cream to dark glass so windows read. Wing windows regrouped as banks of five per classroom (three classrooms, three floors) instead of a uniform 15-grid; wings shortened; east facade given proud centre frontispiece and side pavilions (three-pavilion read) with door/balcony/steps kept. Regression vs stage 3: pavilion+wings massing, tile gables and stucco palette kept. Palette wall stucco, roof barrel tile/dome, accent dark glass, trim cast stone.

## Judge reviews

# Judge review — 07001464 Curley School (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: bell tower is sunken between the wing roofs and barely visible, whereas the photo shows a prominent open belfry with half-dome cap rising well above the central pavilion roofline.
footprintProblem: complex

Critique: Central pavilion plus north/south wings, red barrel-tile gable roofs, stucco palette, frontispiece door/balcony/steps are attempted. Wings are overlong and uniform, classroom windows are a uniform 15-wide grid rather than banks of five 12/12 per classroom, and the east three-pavilion facade does not read. Footprint is a merged 107x110 m campus mass; model is Building One only, shrunk centred, identity_held as complex.

Regression/detail check: Window grid is regular but over-regular/unevidenced in count; silhouette check fails on tower height/cap (cone reads as a small umbrella between roofs), no invented dormers.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: bell tower, though rebuilt, still sits squat between the wing roofs with a small half-dome cap rather than rising prominently above the central pavilion as photographed
footprintProblem: complex

Critique: Stage-5 fix verified: tower shaft/belfry arches/entablature/half-dome cap/finial now visible above central pavilion, windows regrouped as banks of five per classroom, wings shortened, east three-pavilion facade with frontispiece door/balcony/steps. Wings remain overlong/uniform and classroom banks shard-like. Footprint is merged 107x110 m campus mass, model is Building One only shrunk centred, footprint capped at 2.

Regression/detail check: Regression vs stage 3: pavilion+wings massing, barrel-tile gables and stucco palette kept, uniform 15-grid corrected; detail check: tower present but underscaled, no invented dormers, starburst sphere correctly omitted.
