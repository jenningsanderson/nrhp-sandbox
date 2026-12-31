---
nrhp_ref: 88001434
name: Minot--Sleeper Library
state: new-hampshire
county: grafton
city: Bristol
address: 14 Pleasant St.
gers_id: 3e12da71-3c71-4c64-b87f-61938396b47c
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-3 merged): identity confident exact-name
  Minot-Sleeper Library, but model in western portion of 532.8m2 merged oversize outline
  including neighbouring eastern mass, footprint fit 2 (JUDGE)'
lon: -71.73792369
lat: 43.590878544999995
eave_height_m: 4.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001434.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001434.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001434
sculpt: sculpt.py
anchor:
  lon: -71.73792369
  lat: 43.590878544999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000007cac2a453cef51c0fc4c62b59ecb45403bbd9c233cef51c0fddcd0949dcb4540cc5b1a6437ef51c03809efbc9ecb4540d2a5249037ef51c02bcbc639a0cb45406d9e341e36ef51c060de8893a0cb45404fe1ad9836ef51c02f90fbb1a4cb4540c69b46a437ef51c0d6308d70a4cb45404f513fb937ef51c0d516e824a5cb4540360cd58338ef51c088ef69f3a4cb454078712c3938ef51c030b0d870a2cb4540c4ee963f3aef51c0fb6e04f3a1cb454065fd66623aef51c0f4d9a61da3cb45400c6d4ac33aef51c018265305a3cb4540b885f8d13aef51c0b8a75082a3cb4540522d7d433cef51c083948e28a3cb4540bd84af543cef51c000cadfbda3cb4540109777303def51c0cae42f88a3cb45408e8a49c93cef51c0ae1fac10a0cb45400a4d6d043def51c037a79201a0cb45406422a5d93cef51c0675f79909ecb45407cac2a453cef51c0fc4c62b59ecb4540
  bbox:
  - -71.7381097
  - 43.5907465
  - -71.7376781
  - 43.5909773
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (grafton-3 merged): identity confident
    exact-name Minot-Sleeper Library, but model in western portion of 532.8m2 merged
    oversize outline including neighbouring eastern mass, footprint fit 2 (JUDGE)'
  sculptor_agent: f02b1aae-c546-4ccd-aca2-5963ea2f68d9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001434 — Minot--Sleeper Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: identity confident; merged oversize footprint, model in western portion; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1884 one-story brick library, irregular form: gable main block north gable to Pleasant St, shallow wide east projecting bay gable same height, 5ft-deep west projection north half under extended west roof slope, asymmetrical street facade entry west end under one-story gable open wood porch; Gothic arched windows/entry, bracketed overhanging cornice, Stick gable trusses/vergeboards, common-bond brick on cut granite, slate roofs copper ridge, tall brick chimney west slope near rear inner corner of west projection; paired tall arched windows each gable end, lateral arched 2/2 windows (east 1N+2S of bay, west projection 2, west main 3), basement 2-pane windows. Photo (north/east, porch right) viewed.

## Match decision

Chosen GERS `3e12da71-3c71-4c64-b87f-61938396b47c` v1, score 50.1, dist 14.9 m,
area 532.8 m², sources OpenStreetMap. Confident identity by exact name 'Minot-Sleeper Library' score50.1 14.9m, but 532.8m2 OSM outline is merged/oversize (35x24m incl. neighbouring mass east); library modelled in western/central portion per nomination plan, footprint_problem merged. Nearer 019eb7ca 238.8m2 fragment rejected (unnamed ML, no east bay/porch plan).
Anchor = footprint ring vertex-mean (-71.73792369, 43.590878544999995), never the NRHP point
(-71.73806444899998, 43.590612081000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 8.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.
5. Stage-5 fix (HELD judge round): Stick gable truss rebuilt with collar, king post, stepped diagonal struts and vergeboards following both gable slopes (was token boxes); copper ridge cap and gable finial added; regular basement windows on front and both lateral elevations; bracketed cornice extended along lateral eaves. Library remains modelled at nomination size in the western portion of the 532.8m2 merged outline, neighbouring eastern mass not modelled -- footprint held as recorded. Gothic window rhythm unchanged.

Heights eave 4.6 m / total 8.3 m. Eave 4.6m/ridge 8.3m one-story tall library, photo proportion.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 88001434 Minot--Sleeper Library
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/3/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Model sits in western portion of a 532.8m2 merged outline; footprint includes neighbouring mass east.
footprintProblem: merged
Gable main block, east projecting bay, west projection and entry porch match nomination plan.
Paired tall arched gable windows and lateral Gothic windows are correctly placed.
Stick gable truss is token boxes; bracketed cornice and tall chimney are present.
Exact-name identity is confident, but merged oversize footprint fails fit.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Model remains in western portion of the 532.8m2 merged outline including neighbouring eastern mass.
footprintProblem: merged
Stage-5 rebuilds the Stick gable truss (collar, king post, stepped diagonals, vergeboards), adds copper ridge/finial, regular basement windows, and lateral bracketed cornice; Gothic rhythm unchanged.
No regression vs stage 3. Improvement over prior 3.4, but merged footprint fit (<3) holds it despite mean above bar.
