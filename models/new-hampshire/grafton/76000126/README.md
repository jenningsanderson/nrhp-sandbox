---
nrhp_ref: 76000126
name: Frost Place
state: new-hampshire
county: grafton
city: Franconia
address: S of Franconia off NH 116 on Ridge Rd.
gers_id: b95f6c31-8d40-48ab-9efd-751b6445ba71
overture_version: 2
status: finished
held_reason: null
lon: -71.7566222
lat: 44.212887
eave_height_m: 3.4
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000126
sculpt: sculpt.py
anchor:
  lon: -71.7566222
  lat: 44.212887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001173a48e69f051c0e550757e401b46402234828d6bf051c0c68db685421b46404b3acac16cf051c032eebc43401b4640039fd5b86df051c09de62ed3401b464092ccea1d6ef051c0aa0ab20a401b4640ec8db51a6df051c07acecc823f1b46408c26bca96df051c0dac298993e1b4640f398dc836bf051c0c32adec83c1b46401173a48e69f051c0e550757e401b4640
  bbox:
  - -71.756721
  - 44.2127925
  - -71.7564427
  - 44.2129676
publishable: true
footprint_problem: complex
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
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000126 — Frost Place

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Low white frame house ~51x30ft facing Franconia range, porch length of front, 4 windows+1 door behind porch, projecting ell with attic window, rear wing+dormer added, barn 25x27ft separate (2 contributing buildings; barn not modelled). Photo: white clapboard, steep gable main roof, projecting front gable ell right, full porch on posts, central brick chimney, rear wing left.

## Match decision

Chosen top candidate named 'The Frost Place' score 41.9; rejected 6527da6e (6.5m, 82m2, unnamed) as likely barn/outbuilding-scale, not the named house footprint. L-shaped outline fits house+ell+porch.
Chosen GERS `b95f6c31-8d40-48ab-9efd-751b6445ba71` v2, score 41.9, dist 19.3 m,
area 210.5 m², name The Frost Place, sources OpenStreetMap, Microsoft ML Buildings.
Identity: confident (name 'The Frost Place', score 41.9, 19.3m).
Anchor = footprint ring vertex-mean (-71.7566222, 44.2128870), never the NRHP point
(-71.75694468599994, 44.21295383000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -35°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): modelled contributing barn 25x27 ft detached (schematic offset, separate building) with barn doors and loft window; ell and rear wing lowered and made to abut the main block instead of overlapping it, cleaning roof junctions; porch flat slab replaced with sloped shed roof, deck and railings. Regression check: 4-window + centre-door front rhythm unchanged.

Heights eave 3.4 m / total 7.3 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 76000126 Frost Place
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Contributing barn is unmodelled and ell/rear-wing roof junctions overlap crudely.
footprintProblem: complex
Low white frame house, front porch on posts, projecting ell and central chimney match the photo broadly.
Four front windows plus center door and ell attic window follow Section 7.
Porch is a flat slab; rear dormer/wing detail is minimal.
Named house footprint is confident, but the 25x27ft barn is a missing contributing building.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Barn siting is schematic, not its surveyed position; rear dormer/wing detail still minimal.
footprintProblem: complex
Improvement on prior 3.4: 25x27 ft contributing barn modelled, ell/rear wing abut at subordinate heights cleaning roof junctions, porch is now sloped shed roof with deck/rails.
Four-window plus centre-door front unchanged, no regularity regression.
