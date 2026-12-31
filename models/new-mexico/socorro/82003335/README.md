---
nrhp_ref: '82003335'
name: Magdaline House
state: new-mexico
county: socorro
city: Magdalena
address: 3rd and Chestnut Sts.
gers_id: aca507c4-e80c-4bd0-a905-61134712447e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.2380655
lat: 34.1168753
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003335
sculpt: sculpt.py
anchor:
  lon: -107.2380655
  lat: 34.1168753
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e717ca2e3dcf5ac0e7f6370df60e4140d44a7c493ecf5ac0dcd8ec48f50e41409fad83833dcf5ac0c09d9f3df20e41400699092b3acf5ac089f43691f40e41403b3602f13acf5ac0a52f849cf70e41401d5fd61f3ccf5ac0b758f6c9f60e41408ed200393ccf5ac052a7f22cf70e4140588bf4473dcf5ac082453470f60e4140e717ca2e3dcf5ac0e7f6370df60e4140
  bbox:
  - -107.2381767
  - 34.1167676
  - -107.2379253
  - 34.1169315
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003335 — Magdaline House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Text PDF NOT digitized; Block 18 sheet in 82003333 (#93) + photo Third/Chestnut viewed. NW corner Third/Chestnut, gable-roof 1.5-story wood clapboard, shingles gables, rectangular plan inset veranda east+south plain posts, rear low gable section, double-hung plain surrounds, front door top/side lights, stone garage rear contributing.

## Match decision

REASSIGNED to candidate 2 named 'Magdalenie House' 237.1m2 dist83m, rejecting point-in unnamed 202.9m2; GeoHack/Wikipedia coord 34.116853,-107.238053 at named footprint. Spelling variant noted, flagged provisional.
Chosen GERS `aca507c4-e80c-4bd0-a905-61134712447e` v2, area 237.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.23806550, 34.11687530), never the NRHP point (-107.23897252599994, 34.11709477200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.5×12.6 m frame (u at 22.6°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.8 m / total 6.6 m from nomination form and photo proportion.
Gaps/inference: Own text not digitized; garage not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Main roof ridge lowered 6.6 to 6.0m, rear section demoted, windows enlarged and side/rear walls densified to three openings each.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Inset veranda rebuilt as an L wrapping the east and south sides (decks, roofs, plain posts, rails) instead of a single full-front strip; rear low gable section added; shingled gable fields; front door with sidelights and regular double-hung windows on actual wall planes. Remaining: own text not digitized (cross-reference), stone garage omitted, spelling-variant footprint provisional.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
