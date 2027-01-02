---
nrhp_ref: '80002805'
name: Lamb-Ferebee House
state: north-carolina
county: camden
city: Camden
address: NW of Camden on NC 343
gers_id: 4384289e-173f-486f-a74c-60f0a712109d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -76.19602653
lat: 36.35184653
eave_height_m: 5.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002805
sculpt: sculpt.py
anchor:
  lon: -76.19602653
  lat: 36.35184653
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000308d15eb8a0c53c008ecc5ab072d4240addc0bcc8a0c53c00d5b0e4f0a2d4240839fddc68b0c53c0fb4b416d0a2d424089bbd5ce8b0c53c0cbe149c1092d4240c42fab668c0c53c09658bed3092d424041c4bc7d8c0c53c097d4bfda072d4240308d15eb8a0c53c008ecc5ab072d4240
  bbox:
  - -76.1960749
  - 36.3517966
  - -76.1959715
  - 36.3518807
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: aa2f9093-c217-4ccc-a148-09c0e44236ff nc5
  judge_agent: e4794f6a-e495-4267-b29f-36df2de4d897 coordinator (did not sculpt; sculptor
    tranches nc4/nc5; respawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002805 — Lamb-Ferebee House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Ca.1825 two-story double-pile nearly-square frame Federal dwelling, three bays wide, gable roof, one-story shed-roof porch on front (west) and side (south) elevations (1930s/40s, replacing original front porch), one-story frame ell, two double-shouldered exterior chimneys on north elevation, original fenestration retained at first/second floors. East side of NC 343.

Evidence quality: NPS Text/Photos PDFs in cache-shared are the 22,151-byte
"not yet digitized" placeholder for this ref (checked 2026-12-31 tranche);
description above is from the NC HPO nomination text extract / nomination
summary retrieved by web search, not from NPS photos. No photos viewed;
colours are conventional for the documented materials and flagged as inference
where not documented. Mapillary not used.

## Match decision

Chosen candidate 0: score 38.2 (>=34), dist 1.8 m, area 70.3 m2, ML height 6.37 m, margin 38.2 over all other candidates (score 0, >=152 m). Footprint is an L/notched 9.3x9.3 m ML outline, smaller than a full double-pile square, so model massing is fitted inside it (main block + west ell/porch block) and footprint fit is flagged for the judge. Identity confidence: high on location, footprint completeness uncertain.
Chosen GERS `4384289e-173f-486f-a74c-60f0a712109d` v4, score 38.2, dist 1.8 m,
area 70.3 m², sources ['Microsoft ML Buildings'], Overture ML height 6.366255283355713.
Anchor = footprint ring vertex-mean (-76.19602653, 36.35184653), never the NRHP point
(-76.19595843499997, 36.35179914300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°),
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; inferred
   rhythm on undocumented elevations follows the documented pattern.
3. Refinement: cornice/foundation bands, chimneys, porch/portico, steps as
   documented; lettering not modelled.

Heights eave 5.4 m / total 7.4 m from storey count and
nomination/photo proportion (see sculpt.py SPEC note). Gaps/inference are
flagged in held_reason and the match decision above.

## Judge reviews

Awaiting independent judge (separate agent; no JUDGE.md written by sculptor).
