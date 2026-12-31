---
nrhp_ref: '84003452'
name: Washita County Courthouse
state: oklahoma
county: washita
city: Cordell
address: Courthouse Sq.
gers_id: 4533f487-9366-4163-9cec-6714165e463c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.9897021
lat: 35.29067944
eave_height_m: 13.0
total_height_m: 24.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003452
sculpt: sculpt.py
anchor:
  lon: -98.9897021
  lat: 35.29067944
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000930b845355bf58c06f3777aa32a541405e9f39eb53bf58c0da77a0a932a5414034208ce953bf58c000917efb3aa54140b2c34e675dbf58c011ce5d013ba54140a7a267695dbf58c0ecb47faf32a54140b0d9db7756bf58c004f74dab32a54140b0d9db7756bf58c021808a9933a54140c8ab185355bf58c021808a9933a54140930b845355bf58c06f3777aa32a54140
  bbox:
  - -98.9900764
  - 35.2906086
  - -98.9894966
  - 35.2908632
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003452 — Washita County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): taller clock tower with four legible clock discs, twelve-column dome drum and larger copper dome, monumental E/W Ionic porticoes (proud columns, entablature, pediment, arched frontispiece) with broad 10-step stairs, roof inset behind parapet; addressing judge largest discrepancy (underscaled dome/porticoes/stairs). Long/possibly-merged footprint unchanged.
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1910 three-story brick courthouse, domed clock tower centered on top, east and west monumental Ionic porticoes (white columns/pilasters, copper tympanums), entrances raised to second floor via broad concrete staircases, pedimented door frontispieces, first floor red brick, white water table, upper floors yellow brick, copper cornice/entablature, copper dome on twelve yellow-brick arches and twelve white Corinthian columns, four clock faces with lion heads/scrolled pediments, modern metal windows. Photos 1-2 viewed.

## Match decision

Chosen GERS `4533f487-9366-4163-9cec-6714165e463c` v4, score 35.3, dist 4.7 m,
area 1457.5 m², sources Microsoft ML Buildings. score 35.3, dist 4.7m, margin 15.7 over Washita County Museum candidate (rejected: that GERS is the Cordell library/museum 180m north); 52.7x28.1m L footprint, long E-W axis fits E/W portico plan but may include annex/stairs - merged flag.
Anchor = footprint ring vertex-mean (-98.98970210, 35.29067944), never the NRHP point
(-98.98990784699998, 35.29090584100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 13.0 m / total 24.5 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.76, 0.62, 0.38],
roof [0.36, 0.52, 0.46], accent [0.5, 0.24, 0.19], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 84003452 Washita County Courthouse

Scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: monumental identity is underscaled: the domed clock tower is a small low cone with no legible clock faces/columns, and the east/west Ionic porticoes with broad raised stairs barely read on the 52.7 m slab
footprintProblem: merged

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-84003452.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Three stories, red first floor/yellow upper palette and copper tones are present, and window rows are fairly regular. The long possibly-merged footprint makes a warehouse-like block, the copper roof plane dominates, and portico pediments/tympanums, pedimented door frontispieces and twelve-arch/column dome drum are absent. Regression/detail: do not add ornament complexity until dome, porticoes and stairs are correctly scaled; clock faces, not a spire, are the silhouette detail.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 52.7 m possibly-merged slab underscales monumental identity: domed clock tower and E/W Ionic porticoes with broad stairs still small against copper roof plane
footprintProblem: merged
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Dome drum/clock zone and portico columns/stairs enlarged, window rows regular. Regression vs stage-3: clock faces remain silhouette detail (not spire), no ornament added beyond evidence.
