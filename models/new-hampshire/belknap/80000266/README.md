---
nrhp_ref: 80000266
name: Morrill, John J., Store
state: new-hampshire
county: belknap
city: Gilford
address: Belknap Mountain Rd.
gers_id: fbee62cf-84af-4262-ad09-6a75bd0493a1
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (belknap-0): assumptive reassign opposite church
  unverified; wing fenestration undocumented (JUDGE)'
lon: -71.4058364
lat: 43.547501133
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000266
sculpt: sculpt.py
anchor:
  lon: -71.4058364
  lat: 43.547501133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002d38cd4cfad951c059c74cfd17c64540851ed6c0fbd951c06c802d0a16c64540bd2c3762f7d951c0526bf5300fc64540c9f49551f6d951c063748a9f10c6454027c0b0fcf9d951c02416e75e16c64540c2114999f9d951c0005471e316c645402d38cd4cfad951c059c74cfd17c64540
  bbox:
  - -71.4059908
  - 43.5473386
  - -71.4056591
  - 43.5476071
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (belknap-0): assumptive reassign opposite
    church unverified; wing fenestration undocumented (JUDGE)'
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000266 — Morrill, John J., Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Text + Photos viewed: 1857-8 John J. Morrill Store / Mt Belknap Grange, 2.5-story clapboard gable roof low stone foundation at road intersection, west gable facade Belknap Mountain Rd: two doors + two 2/2 store windows under porch roof, three 2nd-story windows, attic window; south side Potter Hill Rd 2 first + 3 above; east rear 2 each floor + attic; Greek Revival pilasters/entablature/frieze/raking cornice, 6/6 sash, brick chimney ridge near east wall; north wing 2.5st at main stepping to 1.5st (1928 form). Photo confirms sign/porch/wing stepping.

## Match decision

Assumptive reassign: REJECTED top 562b21fe 2460.5m2 Gilford Community Church 28.1m; chose fbee62cf 237.5m2 dist32.2m (25-50m with convergence: main+stepped-wing L outline at Belknap Mtn/Potter Hill intersection opposite church). identity_held.
Chosen GERS `fbee62cf-84af-4262-ad09-6a75bd0493a1` v1, score 7.8, dist 32.2 m,
area 237.5 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.405836400, 43.547501133), never the NRHP point
(-71.40593208099995, 43.54789724600005).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at -52°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.
5. Stage-5 fix (`rounds/stage-5.gltf` = candidate): main/wing blocks inscribed in tapered footprint and wing stepped down in plan and height (6.2/5.4/3.6 m eaves) so modelled area no longer exceeds outline; invented regular wing fenestration replaced with sparse offset windows, Greek Revival pilasters/entablature/stepped raking cornice and sign panel (no lettering) added, brick ridge chimney (accent=brick, glass dark). Identity still assumptive-reassigned.

6. Stage-6 fix (`rounds/stage-6.gltf` = candidate): sign panel framed with accent rails + hanging blade sign on bracket (lettering still not modelled), porch deck/steps, 6/6 sash cross-mullions and store-window transom bars on west facade, corner boards at wing step joints and wing eave friezes. Identity still assumptive-reassigned; wing fenestration still conjectural.

Heights eave 6.2 m / total 9.2 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

## Judge reviews

# Judge review — 80000266 Morrill, John J., Store
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Shorten/step north wing to footprint and verify assumptive reassign opposite church; modelled area exceeds outline.
footprintProblem: unsure-match
2.5-story gable store with stepped wing and west porch captures intersection form in photo.
West two doors/store windows, three upper windows and attic window are right; wing fenestration is invented regular sash both sides.
Porch roof/columns and chimney present; sign lettering, pilasters and raking cornice are not modelled.
Rejected church footprint and chose L outline at 32.2 m; convergence plausible but identity held.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Verify assumptive reassign opposite the church and document wing fenestration; sign lettering absent.
footprintProblem: unsure-match
Blocks are inscribed in the tapered outline and wing steps down in plan/height, sparse offset wing windows replace invented regular sash, and pilasters/raking cornice/sign panel/brick chimney are added. West storefront rhythm is retained, but identity is still a 32.2 m reassign and wing openings remain conjectural. Improvement from prior mean 3.20, still below bar.

## Re-judge after stage 6
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Verify assumptive reassign opposite the church and document wing fenestration; sign lettering still absent.
footprintProblem: unsure-match
Framed sign panel, porch deck/steps, west 6/6 sash mullions/store transoms and corner boards are tidy polish with regular west rhythm retained vs stage 3. They do not resolve the stage-5 largest discrepancy: identity remains a 32.2 m reassign, wing openings conjectural, and the hanging blade sign is unsupported added complexity. No net improvement over stage-5 mean 3.40, still below bar.
