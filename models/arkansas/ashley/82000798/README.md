---
nrhp_ref: '82000798'
name: Pugh House
state: arkansas
county: ashley
city: Portland
address: Off US 165
gers_id: db6fb59e-61c4-4b42-9fdb-fa9a7f7510ac
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.51360166
lat: 33.23865552
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000798
sculpt: sculpt.py
anchor:
  lon: -91.51360166
  lat: 33.23865552
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007d7fdeafdde056c0d73043e3899e40401e49939cdde056c012a5187b8a9e4040b92a9a18dce056c0e36833f3899e4040f52ede8fdbe056c046088f368e9e4040da780b7fe1e056c09ebde94c909e40408ddbc3b9e1e056c09f67fd778e9e4040939e33b3e0e056c0ab15b71b8e9e4040046e8214e1e056c077989b148b9e40407d7fdeafdde056c0d73043e3899e4040
  bbox:
  - -91.5137772
  - 33.238583
  - -91.513401
  - 33.2387787
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000798 — Pugh House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

c.1905 Charles L. Thompson two-story frame foursquare, Classical Revival, hipped roof flared eaves, huge wrap porch halfway both sides, unfluted Ionic columns, full entablature, projecting entry twin columns + upper English neoclassical balustrade, urn balusters, two gable dormers multi-pane, 10/1 sash, plate-glass living window leaded transom. Photo viewed from east: white frame, dark hip roof, two chimneys, two dormers, central entry. Separate Photos PDF not digitized (placeholder); photo plate in Text PDF viewed.

## Match decision

Chosen GERS `db6fb59e-61c4-4b42-9fdb-fa9a7f7510ac` v4, score 90.0, dist 0.0 m,
area 497.0 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, margin 75.0 over 250m2 neighbour; identity confident but ML footprint 497m2 is skewed/oversize (35x21.6m bbox) vs foursquare+porch, so model is rooted at anchor at documented scale and footprint fit is flagged too-big/distorted, not stretched to polygon.
Anchor = footprint ring vertex-mean (-91.51360166, 33.23865552), never the NRHP point [-91.51359001599997, 33.23861417200004].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 6.8 m / total 10.2 m from story count and photo proportion.
Palette WALL [0.92, 0.9, 0.84, 1] ROOF [0.25, 0.24, 0.23, 1] ACCENT [0.16, 0.2, 0.22, 1] texture wood, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 82000798 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: skewed oversize ML footprint (497 m2, 35x21.6 m bbox) does not fit the foursquare-plus-porch; model is correctly not stretched to it, so footprint fit fails
footprintProblem: too-big

Two-storey hipped foursquare, wrap porch with Ionic columns/entablature, entry balustrade, dormers and two chimneys match Section 7/photo in form. Openings are sparse in render and 10/1 sash/leaded transom detail is simplified. Regression/detail: regular bays, dormers/chimneys present, no signage; footprint problem is data, not sculpting, and needs rematch/footprint correction.
