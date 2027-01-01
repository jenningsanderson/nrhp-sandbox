---
nrhp_ref: '04000241'
name: New Perry Hotel
state: georgia
county: houston
city: Perry
address: 800 Main St.
gers_id: bc9941ca-29e2-4e26-831a-008ebe0e0ea8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive <=25m score23
lon: -83.73341725
lat: 32.4569445
eave_height_m: 10.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000241
sculpt: sculpt.py
anchor:
  lon: -83.73341725
  lat: 32.4569445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003fff3d78edee54c005fc1a49823a4040bd8bf7e3f6ee54c01ff46c567d3a4040828debdff5ee54c0342f87dd773a4040d314014eefee54c0a9f7544e7b3a404097e2aab2efee54c0c0eb33677d3a404021cced5eeeee54c0d7135d177e3a404027a3ca30eeee54c09c1551137d3a4040cea5b8aaecee54c0f52c08e57d3a40403fff3d78edee54c005fc1a49823a4040
  bbox:
  - -83.733819
  - 32.456783
  - -83.733195
  - 32.457101
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; assumptive <=25m score23
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000241 — New Perry Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 candidate; independent j-ga10 judged stage-3, same-agent re-judge 2.8 HELD (not independent); awaiting independent re-judge. See JUDGE.md.

## Evidence

1925 three-story masonry Neoclassical Revival hotel, stucco, low-pitched hip roof, three-part facade with monumental two-story portico (1965 square Tuscan columns, masonry foyer base, entrance with elliptical fanlights/sidelights, second-floor balcony with cast-iron railing on foyer roof), upper 4/4 and paired 6/6 windows, central first floor fanlights over French doors to concrete terrace with stucco piers/cast-iron railings, 1947 one-story side-gable brick-veneer end wings with gable returns/triangular vents/6/6 windows and rear flat-roof ell, shed dormer vent rear. Complex also includes 1955-59 motel/pool at rear - not modelled (matched main hotel only). Photos 1-2 viewed (front across square, gate posts, portico facade).

## Match decision

Chosen GERS `bc9941ca-29e2-4e26-831a-008ebe0e0ea8` v2, score 23.0, dist 17.0 m,
area 1000.8 m², sources OpenStreetMap, Microsoft ML Buildings. score 23.0, dist 17.0 m (<=25 m assumptive rule, identity_held): two near-equidistant candidates; chose north 1000.8 m2 footprint on Main St side as main hotel, explicitly rejecting south 886.1 m2 candidate as rear motel court. 56.5 m frontage includes 1947 end wings.
Anchor = footprint ring vertex-mean (-83.73341725, 32.4569445), never the NRHP point
(-83.73326572599996, 32.45675509700004). Identity confidence: moderate (identity_held).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 17°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 10.4 m / total 13.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.84, 0.79, 0.68, 1], ROOF [0.38, 0.36, 0.34, 1],
ACCENT [0.45, 0.3, 0.22, 1], texture stucco. Gaps/inference flagged in evidence
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama searches (250 m) returned 0 for the text-only/ambiguous sites checked
and were not used — NPS text/photos were the evidence (text-only where the
Photos PDF is a not-digitized placeholder, noted above).

## Stage 5 fix (f-ga10, local only)

Judge j-ga10 largest discrepancy addressed: portico widened to monumental facade scale (6 square columns, wider pediment/balcony), fanlight French doors, terrace piers and railing. Saved `rounds/stage-5.gltf` (= candidate). Same-agent re-judge (not independent): 3/3/3/3/2 = 2.8, HELD. Remaining largest discrepancy: identity still assumptive (score 23.0, near-equidistant motel-court candidate). footprintProblem: unsure-match. See JUDGE.md.

## Judge reviews

# Judge — 04000241 New Perry Hotel

Independent judge j-ga10 (separate from sculptor), local only. Evidence: nomination
Section 7 text and Photos from cache-ga10 (text-only where the Photos PDF is a
not-digitized placeholder, noted in critique); candidate.gltf rendered with
pipeline/render_gltf_png.py plus a reverse-azimuth render, compared against evidence.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: monumental two-story portico and three-part three-story facade do not read — portico is small, left facade is blank, identity is assumptive
footprintProblem: unsure-match

Low-pitched hip roof, stucco palette and one-story end wings are present, and the reverse view shows a portico with balcony and three window rows on part of the facade. Against Photos 1-2 and Section 7 the portico is under-scaled, fanlights/French doors/terrace piers are not legible, and much of the facade is blank. Match was score 23.0 at 17.0 m under the assumptive rule with a near-equidistant rejected motel-court candidate, so identity remains held. Regression/detail: windows regular where present; no spurious towers/dormers, but gate/terrace features missing.

## Stage-5 re-judge — f-ga10 (same agent as fixer, NOT independent)

Fix applied: portico widened to monumental facade scale (6 square columns, wider pediment/balcony), fanlight French doors, terrace piers and railing. Rendered candidate.gltf (= rounds/stage-5.gltf) with pipeline/render_gltf_png.py and compared against cache-ga10 evidence / prior j-ga10 critique. Regression/detail: no new floating elements seen in render; regular windows stay regular.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: identity still assumptive (score 23.0, near-equidistant motel-court candidate)
footprintProblem: unsure-match

## Independent re-judge — rj-ga10 (separate from sculptor and fixer, local only)

Evidence: cache-ga10 nomination Section 7 text + Photos (text-only where Photos PDF is not-digitized placeholder, noted below); candidate.gltf verified identical to rounds/stage-5.gltf, rendered with pipeline/render_gltf_png.py plus reverse-azimuth render, compared vs evidence and rounds/stage-3.gltf for regression. Rubric: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean >= 3.5, none < 3, footprint >= 3.

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: identity assumptive (score 23.0, near-equidistant motel-court candidate) and portico still recessed/under-scaled vs monumental three-part facade
footprintProblem: unsure-match

Reverse render shows widened portico/balcony, fanlight doors, terrace piers and three window rows on part of facade, improving stage-3; hip roof, stucco and end wings match Photos 1-2 in outline. Left facade remains blank, portico does not read monumental, and a small detached X element floats beside roof in both views. Regression/detail: windows regular where present, no spurious towers; floating element is a defect.
