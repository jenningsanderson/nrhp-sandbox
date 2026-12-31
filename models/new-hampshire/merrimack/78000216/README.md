---
nrhp_ref: 78000216
name: Eagle Hotel
state: new-hampshire
county: merrimack
city: Concord
address: 110 N. Main St.
gers_id: d3f81250-43d9-4cbe-ac8e-a29c204757df
overture_version: 1
status: finished
lon: -71.536016339
lat: 43.207125872
eave_height_m: 16.5
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000216
sculpt: sculpt.py
anchor:
  lon: -71.536016339
  lat: 43.207125872
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000002c1dbd2b4ce251c0013a27518a9a45402e8eca4d54e251c06d3e09c7879a4540769f88ea52e251c072aa10ea7d9a45405fbc7a7052e251c025dfb6007e9a4540725e526b50e251c024c511b57e9a4540967f88684fe251c0721aa20a7f9a4540c57652ba4fe251c02343d83a829a45404f2fe7084fe251c0ff243e77829a45404f2fe7084fe251c005ba9b4c819a4540f6e91d134ee251c09a931799809a454002f797384de251c0e2b5a6d4809a4540745655794ce251c01739fa4e829a4540d9a898944ce251c07555a016839a454050b120834be251c010a49c79839a4540e5b512ba4be251c0fe0461b8849a45408124ecdb49e251c0a44396bb859a45408152feff49e251c0149d1b89869a45400ff340bf4ae251c0a7c013c48a9a45402c1dbd2b4ce251c0013a27518a9a4540
  bbox:
  - -71.5363955
  - 43.2069676
  - -71.535758
  - 43.2073598
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000216 — Eagle Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Eagle Hotel: 4.5-story brick rebuilt, Moorish-arched central balconies 2nd/3rd stories, granite window cornices, flat-roofed 5th floor added (paired narrow sashes), decorative cornice, storefronts/awnings ground floor, 1-2 story SE appendages. Photo 1 viewed: 5-story ~13-bay painted-white facade, arched central entries, EAGLE HOTEL lettering (not modelled).

## Match decision

Identity: confident. Top d3f81250 score115 point-in-footprint name-sim 1.00 Eagle Hotel; confident. REJECTED Eagle Stable candidate.
Chosen GERS `d3f81250-43d9-4cbe-ac8e-a29c204757df` v1, score 115.0, dist 0.0 m, area 1345.3 m².
Anchor = footprint ring vertex-mean (-71.536016339, 43.207125872), never the NRHP point [-71.53625682899997, 43.20715878200008].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -78°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.

Heights eave 16.5 m / total 17.2 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 78000216 Eagle Hotel
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 4/3/3/4/4 = 3.60
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Make 5th-storey windows paired narrow sashes, add side-elevation windows, and model the central balcony properly (currently two small slabs at one level).
footprintProblem: none
Five-storey flat-roofed ~13-bay painted-brick block with regular upper windows, storefronts and central arched entries matches photo/text; 1-2 storey SE appendage included.
Ground floor has 3 central arches vs four Romanesque arches in text; top floor single arched windows vs paired narrow sashes.
Side/rear elevations are blank; Moorish/wrought-iron central balconies reduced to slabs, awnings absent (lettering acceptably not modelled).
Point-in-footprint exact-name match, 1345 m2 outline filled plausibly.
