---
nrhp_ref: 08000692
name: Hugo Municipal Pool
state: colorado
county: lincoln
city: Hugo
address: Jct. of US 287 and 6th Ave.
gers_id: ca477092-5f05-480a-8d66-6318487aa290
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.46585264000001
lat: 39.13335492
eave_height_m: 3.6
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000692
sculpt: sculpt.py
anchor:
  lon: -103.46585264000001
  lat: 39.13335492
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003c003d68d1dd59c02622574513914340359c8df0d1dd59c0f719bc54119143407ef89e36cfdd59c034805c870f914340845c4eaecedd59c06288f777119143403c003d68d1dd59c02622574513914340
  bbox:
  - -103.4659387
  - 39.1332864
  - -103.4657398
  - 39.1334006
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000692 — Hugo Municipal Pool

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; reassigned from pool footprint to bathhouse-size footprint. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

Bathhouse 50x22ft 1-story+basement, adobe/CMU concrete stucco, flat rolled roof, rounded corners Streamline grooves parapet, ribbon pivot windows curving corners, central south door. Photos not digitized. REJECT point-in pool footprint 626m2; bathhouse-size candidate 112m2 dist9.2m chosen.

## Match decision

Chosen GERS `ca477092-5f05-480a-8d66-6318487aa290` v2, candidate #1, score 30.8, dist 9.2 m,
area 111.7 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 9.2m'].
Footprint problem: reassigned from pool footprint to bathhouse-size footprint.
Anchor = footprint ring vertex-mean (-103.46585264000001, 39.13335492), never the NRHP point [-103.46583475599999, 39.133467162000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×6.7 m block on footprint axes (u at 157.1°,
   front at +v), flat roof, eave 3.6 m / total 4.2 m.
2. Openings/features: 5 front bays, 1 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.85, 0.82, 0.75, 1] roof [0.5, 0.48, 0.45, 1],
   texture stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 08000692 Hugo Municipal Pool

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.20)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: Streamline rounded corners, parapet grooves and curving ribbon pivot windows absent; plain flat-roof rectangle vs text
footprintProblem: none
