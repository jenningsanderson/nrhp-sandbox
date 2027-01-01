---
nrhp_ref: '95000716'
name: Fannin County Courthouse
state: georgia
county: fannin
city: Blue Ridge
address: Jct. of W. Main and Summit Sts.
gers_id: 1a73e8a5-ef73-46c9-9e43-ad97ce0e1673
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.32726504
lat: 34.86392234
eave_height_m: 8.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000716
sculpt: sculpt.py
anchor:
  lon: -84.32726504
  lat: 34.86392234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000f50c86dff21455c01717a29e996e414053ca6b25f41455c06f14b4249b6e414076b11f18f61455c0661c7e92966e4140fa394f86f41455c0fbb37ae2946e4140d6a88768f41455c0c6580119956e4140e9a683abf21455c0c7d40220936e414095607138f31455c0df782dd7916e4140ae073829f11455c0fe83a33f8f6e41406d606177f01455c068eca6ef906e41403e699725f01455c0c293cca0906e41409ed32cd0ee1455c038a45181936e4140e5f5bb0bef1455c085f9e1d6936e4140d9ee7959ee1455c0cbe7267b956e414091f12895f01455c0beeb7df4976e414055d6db0bf11455c07de882fa966e41408afa6e04f31455c0b8843243996e4140f50c86dff21455c01717a29e996e4140
  bbox:
  - -84.3275204
  - 34.8637466
  - -84.3270477
  - 34.8641096
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000716 — Fannin County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 candidate; independent j-ga10 judged stage-3, same-agent re-judge 3.6 PASS (same-agent) (not independent); awaiting independent re-judge. See JUDGE.md.

## Evidence

1937 PWA two-story brick Neoclassical Revival courthouse with basement, side-gabled raised-seam metal roof, prominent cornice and finials, symmetrical facade, front-gabled pedimented portico on four round fluted plain-capital columns plus two pilasters, recessed double-door entrance with leaded transom, 6/6 windows (flat-arched lintels, decorative panels, brick beltcourse below first floor), 3/1 basement windows. Three parts: front block 85x46.5 ft, central courtroom 51x60 ft, rear 59 ft wide; 26x29 ft NE one-story addition post-1976. Photos 1-2 viewed (portico front).

## Match decision

Chosen GERS `1a73e8a5-ef73-46c9-9e43-ad97ce0e1673` v2, score 90.0, dist 0.0 m,
area 783.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, named The Arts Center (historic courthouse reuse), margin 46.5; rejected 2214 m2 named Fannin County Courthouse 21.5 m NE as the modern courthouse - footprint 26x39 m matches nomination three-part dimensions.
Anchor = footprint ring vertex-mean (-84.32726504, 34.86392234), never the NRHP point
(-84.32720225299994, 34.863874374000034). Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -125°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 8.2 m / total 12.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.52, 0.3, 0.23, 1], ROOF [0.55, 0.57, 0.59, 1],
ACCENT [0.88, 0.85, 0.78, 1], texture brick. Gaps/inference flagged in evidence
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama searches (250 m) returned 0 for the text-only/ambiguous sites checked
and were not used — NPS text/photos were the evidence (text-only where the
Photos PDF is a not-digitized placeholder, noted above).

## Stage 5 fix (f-ga10, local only)

Judge j-ga10 largest discrepancy addressed: finials seated on cornice pedestals at eave height (were floating at ridge height), darker brick. Saved `rounds/stage-5.gltf` (= candidate). Same-agent re-judge (not independent): 3/4/4/3/4 = 3.6, PASS (same-agent re-judge, not independent). Remaining largest discrepancy: central courtroom roof planes still intersect awkwardly. footprintProblem: none. See JUDGE.md.

## Judge reviews

# Judge — 95000716 Fannin County Courthouse

Independent judge j-ga10 (separate from sculptor), local only. Evidence: nomination
Section 7 text and Photos from cache-ga10 (text-only where the Photos PDF is a
not-digitized placeholder, noted in critique); candidate.gltf rendered with
pipeline/render_gltf_png.py plus a reverse-azimuth render, compared against evidence.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: finials render as small detached floating cones beside the building and the central courtroom block roof is a confused intersecting hip
footprintProblem: none

Two-story brick massing, side-gabled front block, pedimented portico on four columns, regular 6/6-style window rhythm and basement windows match Photos 1-2 well; this is the strongest model in the tranche. Brick renders tan and the rear/central roof planes do not resolve into the documented three-part plan. Regression/detail: window regularity is good, pediment medallion present, but floating finials are a clear detail defect and must be seated on the cornice or removed.

## Stage-5 re-judge — f-ga10 (same agent as fixer, NOT independent)

Fix applied: finials seated on cornice pedestals at eave height (were floating at ridge height), darker brick. Rendered candidate.gltf (= rounds/stage-5.gltf) with pipeline/render_gltf_png.py and compared against cache-ga10 evidence / prior j-ga10 critique. Regression/detail: no new floating elements seen in render; regular windows stay regular.

Scores: 3/4/4/3/4 = 3.6
Verdict: PASS (same-agent re-judge, not independent)
Largest discrepancy: central courtroom roof planes still intersect awkwardly
footprintProblem: none

## Independent re-judge — rj-ga10 (separate from sculptor and fixer, local only)

Evidence: cache-ga10 nomination Section 7 text + Photos (text-only where Photos PDF is not-digitized placeholder, noted below); candidate.gltf verified identical to rounds/stage-5.gltf, rendered with pipeline/render_gltf_png.py plus reverse-azimuth render, compared vs evidence and rounds/stage-3.gltf for regression. Rubric: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean >= 3.5, none < 3, footprint >= 3.

Final scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: central/rear courtroom roof planes intersect awkwardly and do not resolve documented three-part plan
footprintProblem: none

Strongest in batch: two-story brick massing, pedimented portico on four columns with medallion, regular window/basement rhythm match Photos 1-2; stage-5 seated finials (stage-3 floating cones gone). Brick still tan, right/rear elevations blank-ish, central roof confused. Regression/detail: window regularity good, finials now seated, no statue/spire confusion; mean below 3.5 pass bar on independent view.
