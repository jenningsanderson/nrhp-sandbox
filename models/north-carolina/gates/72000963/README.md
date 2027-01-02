---
nrhp_ref: '72000963'
name: Elmwood Plantation
state: north-carolina
county: gates
city: Gatesville
address: E of Gatesville near jct. of SR 1400 and NC 37
gers_id: e1e7cca6-dfc0-48bc-a545-319e097e76c1
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: >25m from NRHP point, coordinate-convergence
  match'
lon: -76.699552
lat: 36.3941178
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000963.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000963.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000963
  substitute_evidence: https://en.wikipedia.org/wiki/Elmwood_Plantation
sculpt: sculpt.py
anchor:
  lon: -76.699552
  lat: 36.3941178
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c68a1a4cc32c53c0c10298327032424008944db9c22c53c0a73e90bc73324240adfa5c6dc52c53c0232c2ae2743242407d76c075c52c53c071c971a774324240b84082e2c72c53c07c43e1b375324240d53f8864c82c53c0fbcc599f72324240dc645419c62c53c0904ab1a371324240d68d7747c62c53c0b554de8e703242406c257497c42c53c0cdb051d66f3242404278b471c42c53c0f6436cb070324240c68a1a4cc32c53c0c102983270324240
  bbox:
  - -76.699731
  - 36.394038
  - -76.699385
  - 36.394217
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: >25m from NRHP point, coordinate-convergence
    match'
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000963 — Elmwood Plantation

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1822 two-story three-bay Federal frame house, side-hall plan, two-story two-bay rectangular side wing; separate gambrel-roof frame kitchen not modelled. NPS PDFs not digitized; web text extract only, no photo viewed; porch/chimneys/colors inferred.
Substitute evidence cited: https://en.wikipedia.org/wiki/Elmwood_Plantation (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `e1e7cca6-dfc0-48bc-a545-319e097e76c1` v4, score 12.3, dist 27.7 m,
area 367.8 m², sources Microsoft ML Buildings.
Only candidate, 27.7m from NRHP point, score 12.3, 367.8m2; published coordinates 36.394167,-76.699444 fall at this footprint, and plan size fits main block+wing. Reassigned by coordinate/size convergence despite >25m point offset.
Anchor = footprint ring vertex-mean (-76.69955200, 36.39411780), never the NRHP point [-76.69915071799994, 36.393928291000066].
Identity: identity held: >25m from NRHP point, coordinate-convergence match.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-14, 6, -6, 6, 6.2, 'gable_u', 9.0), (6, 15, -5, 5, 6.2, 'gable_u', 8.6)] on u-axis at -15°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.

Palette wall [0.94, 0.92, 0.85, 1], roof [0.38, 0.37, 0.36, 1], accent [0.55, 0.35, 0.28, 1], texture wood.
Heights eave 6.2 m / total 9.0 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 72000963 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 3/2/2/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: No entrance door is modelled anywhere on the house, and identity rests on the sole candidate 27.7 m from the NRHP point (score 12.3) with web-text evidence only and no photo viewed; gambrel-roof kitchen omitted.
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Main 3-bay x 2 + two-story 2-bay wing massing follows the text, but wing has front windows only, rear elevations are near-blank, porch/chimneys/colours are inferred, and rects (~330 m2) underfill the 367.8 m2 footprint. Side-hall plan implies an offset entry that the symmetric facade + invented porch does not express.

## Regression / detail check
Windows regular where present; missing door is a basic completeness failure, not a regression. Add side-hall entry, rear/wing fenestration, and verify identity/orientation from nomination material.
