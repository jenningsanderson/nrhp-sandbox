---
nrhp_ref: '85000326'
name: Ball, D. C., House
state: new-mexico
county: san_juan
city: Aztec
address: 300 San Juan
gers_id: 58d4bc5f-65a4-4dce-b0bc-bbac16f043d5
overture_version: 4
status: finished
held_reason: null
lon: -107.9890059375
lat: 36.824218450000004
eave_height_m: 3.6
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000326
sculpt: sculpt.py
anchor:
  lon: -107.9890059375
  lat: 36.824218450000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f02ce68c4dff5ac01f08da2e7e694240687d25eb4bff5ac0a87b53477d694240680af8904bff5ac0c5eaeae97e694240ce8de9094bff5ac00750429f7e6942406f9f55664aff5ac0db961293816942408cb2c8c04bff5ac0fff62b53826942401596d3f94bff5ac0477b174a81694240e50e9bc84cff5ac058422dbc81694240f02ce68c4dff5ac01f08da2e7e694240
  bbox:
  - -107.9891083
  - 36.8241357
  - -107.988916
  - 36.8242897
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000326 — Ball, D. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed. D.C. Ball House 300 San Juan, 1901-02 Hipped Cottage, shiplap over frame, small enclosed eaves frieze board, slender porch columns, oriel with decorative wood shingle sides, symmetrical massing hipped roof, off-center porch with two doors. Photo: one-story hip roof, chimney near ridge, inset corner porch, tall windows.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `58d4bc5f-65a4-4dce-b0bc-bbac16f043d5` v4, score 35.7, dist 4.3 m,
area 174.8 m², sources Microsoft ML Buildings.
Score 35.7 (>=34), 175m2 ML footprint 4.3m from point at San Juan St corner; size/hipped-cottage plan converge. Anchor unverified (ML trace).
Anchor = footprint ring vertex-mean (-107.9890059375, 36.824218450000004), never the NRHP point
(-107.98904427799994, 36.82410111200005).

## Model / stages / palette / heights

1. Massing: one-story shiplap cottage, hipped roof, inset porch corner.
2. Openings/features: two porch doors, tall windows, oriel on side.
3. Refinement: frieze band, slender porch columns, chimney, steps.

Heights eave 3.6 m / total 6.7 m: One story + steep hip from Section 7/photo.
Gaps/inference: Front direction inferred SE to street corner; oriel side from photo only.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Oriel and inset corner porch — the identifying features — barely read; roof pitch shallower than photo

Stage-5 changes: steeper symmetrical hip (total 6.0 to 6.7 m); shingled oriel deepened on a corbel base with side sash; inset corner porch given frieze beam, rail and stouter slender columns; taller windows, dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85000326 Ball, D. C., House (san_juan, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85000326-render.png`, 4 azimuths; stage-2 render `85000326-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Oriel and inset corner porch — the identifying features — barely read; roof pitch shallower than photo
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
One-story shiplap hipped cottage with two porch doors and chimney is broadly right, but the symmetrical steep hip, slender porch columns, frieze/enclosed eaves and shingled oriel are weak or missing in render.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: oriel decorative shingle sides, tall window proportions and corner-porch inset need strengthening. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: steeper symmetrical hip, deepened shingled oriel on corbel base and inset corner porch with frieze/rail now read; taller dark sash. Plan remains more elongated than the near-square photo cottage.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Elongated plan vs near-square photo cottage
footprintProblem: none
