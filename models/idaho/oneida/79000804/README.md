---
nrhp_ref: '79000804'
name: Co-Op Block and J. N. Ireland Bank
state: idaho
county: oneida
city: Malad City
address: Main and Bannock Sts.
gers_id: 27e899e6-061e-4764-913a-62b4c25b9521
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.245631462
lat: 42.186366231
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000804
sculpt: sculpt.py
anchor:
  lon: -112.245631462
  lat: 42.186366231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000007461a417b50f5cc00d8b51d7da1745401a3048fab40f5cc022e3512ae1174540060fd3beb90f5cc004caa65ce11745408fc4cbd3b90f5cc04298dbbddc1745401fb935e9b60f5cc0d124b1a4dc174540f03499f1b60f5cc0c0ed0912db17454005db8827bb0f5cc0a2d45e44db17454065e3c116bb0f5cc053cf8250de174540287d21e4bc0f5cc0f3c64961de1745406a6caf05bd0f5cc08066101fd8174540e4a08499b60f5cc04e29af95d0174540d34f38bbb50f5cc07dad4b8dd0174540d926158db50f5cc0e4f736fdd91745407461a417b50f5cc00d8b51d7da174540
  bbox:
  - -112.245912
  - 42.186052
  - -112.245421
  - 42.186565
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000804 — Co-Op Block and J. N. Ireland Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged two-section block in one footprint; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Co-op Block (1893 L-shaped wings, angled faces on Main and Bannock) + J.N. Ireland Bank flat-iron corner section (1907), brick originally red now whitewashed, two stories. Corner bank: Second Renaissance Revival, plain cornices, square-headed second-story windows with stepped brick courses and flat pilasters, wide horizontal first-story bands, narrow corner entrance wall with round-arched door up curved steps flanked by Ionic columns on tall bases supporting entablature/flat cornice, tall round-arched window above with balustrade and voussoir brickwork, cornice ornament with volutes/finial knobs, 'BANK' pediment (lettering not modelled). 1893 wings: near-identical facades, metal cornices on paired brackets over shopfronts, paired segmental-arched double-hung sash with transoms/keystones in each bay, stepped/toothed brick courses, central pediment (one surviving), carved grotesque faces at corners. Photo 1 (view from southeast) and Photo 3 (from south) viewed.

## Match decision

Point-in-footprint, corrected score 90.0, dist 0.0 m, area 1437.7 m2, diagonal L/flat-iron outline modelled as footprint prism; margin over next candidate (16.0).
Chosen GERS `27e899e6-061e-4764-913a-62b4c25b9521` v2, corrected score 90.0, dist 0.0 m,
area 1437.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-112.245631462, 42.186366231), never the NRHP point
(-112.24567769999999, 42.18642384200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.2 m / total 9.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Grotesque faces, lettering, volutes not modelled; shopfronts simplified; rear/courtyard elevations plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: rectangular trim bands that floated across the diagonal L/flat-iron footprint removed; all bands now follow the diagonal/east/corner footprint edges segment by segment. 1893 Co-Op wing differentiated from the 1907 bank: paired segmental-arched sash + shopfronts with transom strips and surviving central pediment slab on the diagonal vs square/flat-headed bank windows with pilasters and wide first-story bands; corner entrance with Ionic columns on tall bases, entablature, BANK pediment block and finials. Invented identical rear grids replaced with sparse openings.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.

## Stage-6 fix (2026-12-30)

Stage-6 fix: Roof rebuilt flat/low behind parapet cornices: flat cap below a raised parapet band following every footprint edge, no pitched roof slabs; BANK/central pediments retained as thin parapet pediments (central lowered). Shopfronts given glazing/stallriser/transom articulation, cornice brackets extended. Regression: diagonal bands, 1893/1907 differentiation and corner entrance retained.

`rounds/stage-6.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
