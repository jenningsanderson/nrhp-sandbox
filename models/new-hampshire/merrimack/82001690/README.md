---
nrhp_ref: 82001690
name: Foster, Reuben, House and Cleaves, Perley, House
state: new-hampshire
county: merrimack
city: Concord
address: 64 and 62 N. State St.
gers_id: 1ed6f751-2f78-47b0-8a36-182952e3e873
overture_version: 2
status: finished
held_reason: null
lon: -71.54022235
lat: 43.2100297625
eave_height_m: 7.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001690.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001690.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001690
sculpt: sculpt.py
anchor:
  lon: -71.54022235
  lat: 43.2100297625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000af92342493e251c0a387eb62e49a4540b4603d4995e251c02d712e0fe39a4540c6cecaac94e251c0ab3c26f7e09a4540f6c8303894e251c01092054ce09a45405b632bc393e251c03ab58e05e09a45405d7237e38fe251c0ce829a6be29a45401b52fb6390e251c0c7a58526e49a454002f04fa992e251c0c8d9cfbde29a4540af92342493e251c0a387eb62e49a4540
  bbox:
  - -71.5403617
  - 43.2099616
  - -71.5400322
  - 43.2100948
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 608e3c9a-8b64-4110-ab5b-ff1107b05948
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001690 — Foster, Reuben, House and Cleaves, Perley, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; two-house listing, both footprints modelled, primary GERS Foster (64), Cleaves (62) second FOOTPRINTS entry. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

Pair of c.1848/c.1850 two-story Greek Revival temple-plan houses, mirror images: gable roofs, west pedimented tristyle Doric porticos with second-floor porches/balustrades halfway up columns, flushboard 3-bay facades, clapboard sides, 6/6 (Foster) / 2/2 (Cleaves) sash, entrances Foster south bay / Cleaves north bay, side gable wings toward each other (Foster wing south with c.1870 two-story bay, Cleaves wing north, paired sash), Cleaves bracketed ogee cornice + arched attic windows + heavy south window caps, rear sheds/stables east. Photo viewed: both houses from Court/N State.

## Match decision

Chosen BOTH top candidates as the two listed houses: Foster 64N 1ed6f751 v2 score37.5 dist2.5m 213m2 (north) + Cleaves 62N eddb9f73 v2 score33.0 dist7.0m 235.5m2 (south); confident pair, mirror L footprints converge with text. Rejected 3934d9ff 1280m2 279m away. Anchor=Foster ring vertex-mean; Cleaves built with own sculptor in same frame and merged.
Anchor = footprint ring vertex-mean (-71.54022235, 43.2100297625), never the NRHP point
(-71.54031177699994, 43.20995004000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 23.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 7.4 m / total 10.4 m from nomination form/dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001690 Foster, Reuben, House and Cleaves, Perley, House
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 4/3/4/4/4 = 3.80
Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Foster's c.1870 two-storey bay is a flattened block at the wing end; rebuild it as a projecting bay on the wing's south face.
footprintProblem: none

Both listed houses are modelled on their two footprints as mirror-image temple-plan Greek Revival houses, wings toward each other — the pair identity is confident.
Tristyle Doric porticos, second-floor porches with balustrades, flushboard three-bay facades and reversed entrances (Foster south, Cleaves north) match text and photo.
Cleaves bracketed cornice and arched attic window are indicated; side elevations are generic regular windows beyond the documented evidence.
White clapboard, dark gable roofs and single chimneys per house are plausible; rear sheds/stables are only hinted by shed roofs.
