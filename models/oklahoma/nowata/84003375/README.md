---
nrhp_ref: '84003375'
name: Nowata County Courthouse
state: oklahoma
county: nowata
city: Nowata
address: 229 N. Maple St.
gers_id: 57f0c8d5-2918-4046-9a33-fe12e8ced652
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: reassigned candidate (see match); awaiting independent
  judge'
lon: -95.63843873
lat: 36.70262171
eave_height_m: 10.5
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003375
sculpt: sculpt.py
anchor:
  lon: -95.63843873
  lat: 36.70262171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000011c9eb1cdee857c0fc17ad48f1594240f99d2633dee857c0f1193f43ee59424030ce2912dde857c06864462eee5942406ba1bf2bdde857c011e335afea5942406eb36785d8e857c09a0ef857ea5942402c96c73fd8e857c0dd0c37e0f35942404d15e703dde857c01220f939f45942406b8ab619dde857c09ce16135f159424011c9eb1cdee857c0fc17ad48f1594240
  bbox:
  - -95.638562
  - 36.7024641
  - -95.6381988
  - 36.7027657
publishable: false
footprint_problem: none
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
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: reassigned candidate (see match); awaiting
    independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003375 — Nowata County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1910 three-story stone and red-brick courthouse, hipped red-tiled roof, rusticated stone ground floor, raised main entrance up concrete stairs with stepped stone piers, central front projection ~5ft, recessed entrance framed by two monumental columns supporting third-floor balcony, broad stone frieze inscribed NOWATA COUNTY, tin projecting cornice, low parapet, entry portico pediment with carved stone wreath/eagle tympanum, small octagonal cupola. Photo 1 (front, facing NE) viewed.

## Match decision

Chosen GERS `57f0c8d5-2918-4046-9a33-fe12e8ced652` v2, score 15.2, dist 24.8 m,
area 885.4 m², sources OpenStreetMap, Microsoft ML Buildings. REJECTED nearest cand0 925290dc (score34.9,5.1m,247m2,22x14.5m) and cand1 (186m2) as too small for 3-story courthouse; chosen cand2 57f0c8d5 score15.2 dist24.8m area885m2: 32.5m N-S front x 26.8m deep main block west of Maple St with NRHP point in street east of east facade, size/address convergence; identity_held. West protrusion modelled as lower annex (undocumented in nomination).
Anchor = footprint ring vertex-mean (-95.63843873, 36.70262171), never the NRHP point
(-95.63792510399998, 36.70267015300004).
## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 10.5 m / total 17.4 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.52, 0.28, 0.22, 1] ROOF [0.55, 0.22, 0.16, 1]
ACCENT [0.2, 0.22, 0.25, 1] texture brick. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 84003375 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: monumental entrance columns, balcony, portico pediment and legible octagonal cupola are missing/buried
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Three-story block, red hipped roof and regular bays are right in outline, but identity features that make it a courthouse do not read; rusticated ground floor/frieze weak. Match is identity_held reassignment (nearest rejected as too small, chosen 885m2 at 24.8m) so footprint fit is size-convergence only. Regression/detail: windows regular; cupola must rise clear of roof, not a nub; no statue/spire confusion.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Portico columns/balcony/cupola now present but small/buried; reassigned identity and mean below bar.
