---
nrhp_ref: '97001089'
name: Mizell, William, Sr., House
state: georgia
county: charlton
city: Folkston
address: 101 Palm St.
gers_id: d40f0b57-687e-4b22-b9af-fdfee4368e4a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive match 18.5m score 21.5, complex 392m2 outline (final
  judge: publishable only as held, no leaveOffMap)'
lon: -82.00773475
lat: 30.83395715
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001089
sculpt: sculpt.py
anchor:
  lon: -82.00773475
  lat: 30.83395715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000c5b93c8c7f8054c016f142df82d53e400caeb9a37f8054c0818758b384d53e4023a534f6808054c0f8eb04ea83d53e40008a366c808054c05142fa3779d53e4089b5f814808054c05da8fc6b79d53e40120fcde17f8054c00ba2a47675d53e40e420d73c7d8054c01cd94b0977d53e40907ea0817d8054c0f02d51627cd53e4043cdebe37c8054c00eff44c07cd53e4007567a127d8054c04134a95780d53e401facb5e67d8054c00cf3d4d97fd53e40492b63e87d8054c0a1e0bdfe7fd53e40540493767e8054c07d0adbaa7fd53e40420ccfa67e8054c0462d286783d53e40c5b93c8c7f8054c016f142df82d53e40
  bbox:
  - -82.0078712
  - 30.8338236
  - -82.0076227
  - 30.8340561
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; assumptive match 18.5m score 21.5, complex 392m2 outline
    (final judge: publishable only as held, no leaveOffMap)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001089 — Mizell, William, Sr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

Two-story frame restrained Neoclassical house, one-story wrap-around porch on paired Doric columns with partially intact roof balustrade, porte cochere on east side, enclosed rear porch/kitchen conversion, large lot. Photos 1-2 viewed (front through trees; side with porte cochere).
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `d40f0b57-687e-4b22-b9af-fdfee4368e4a` v4, score 21.5, dist 18.5 m,
area 392.0 m², sources Microsoft ML Buildings.
Nearest candidate 18.5m, score 21.5, area 392.0m2 complex 15-pt outline (house+wrap porch+porte cochere); 92.1m2 candidate at 21.0m rejected as outbuilding-scale, named Mizell's House of Flowers 168m rejected. Assumptive, identity_held.
Anchor = footprint ring vertex-mean (-82.00773475, 30.83395715), never the NRHP point
(-82.00803839599996, 30.833900820000053).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.1×21.3 m frame (u at 99.9°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): shrank main block 18×15→15×11.5 m and hip ridge 10.0→8.8 m, enlarged wrap-around porch (front+sides, paired Doric r0.17, deck+roof balustrades) and porte cochere, regularised side windows; match still assumptive, footprint unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 6.6 m / total 9.0 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `clapboard` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 97001089 (independent judge j-ga9, separate from sculptor)

Scores: 2.5/2.5/2.5/3/2.5 = 2.6
Verdict: HELD
Largest discrepancy: 18x15 m main block under a huge blank hip roof swallows the documented one-story wrap-around porch; paired Doric columns, balustrade and east porte cochere barely read
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Section 7 + Photos 1-2 viewed (front through trees, side/porte cochere). Model codes paired columns/balustrade/porte cochere, but render is dominated by blank clapboard walls and overscaled roof; window rhythm sparse/irregular-looking on sides. Match assumptive: 18.5 m, score 21.5, complex 392 m2 outline. Regression/detail: front bays regular in code, side openings too few; chimneys present but roof silhouette too massive, no dormers/signage documented.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3/2.5/3/3/2.5 = 2.8
Verdict: HELD
Largest discrepancy: blank side walls and overscaled hip roof still swallow the one-story wrap-around porch; paired Doric columns/balustrade/porte cochere read only at the front corner
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Stage-5 improvement vs stage-3: main block/ridge shrunk, wrap porch and porte cochere enlarged, side windows regularised — but render side elevation remains largely blank with sparse openings, unlike the porched house in Photos 1-2. Regression/detail: no unevidenced complexity; chimneys present, no dormers/signage documented. Match assumptive (18.5 m, score 21.5, complex 392 m2 outline); publishable only as held with flag.
