---
nrhp_ref: '90001372'
name: Cooper, Robert Lafayette, House
state: north-carolina
county: cherokee
city: Murphey
address: 109 Campbell St.
gers_id: 4312fe5b-67fb-4226-a5e9-0ab8cb6b3a37
overture_version: 1
status: finished
held_reason: null
lon: -84.0304544
lat: 35.08713075
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001372
sculpt: sculpt.py
anchor:
  lon: -84.0304544
  lat: 35.08713075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d6c9560f10155c0f282e38d278b4140b96702eaf20155c026ec91bc298b41406b96708df40155c0e63686a5268b4140bf9a0304f30155c0b2cdd776248b41400d6c9560f10155c0f282e38d278b4140
  bbox:
  - -84.0305513
  - 35.0870503
  - -84.0303575
  - 35.0872112
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 133097a7-0288-4fa5-a26a-ad4dbf7b8fd7 ncF
  judge_agent: b574e50a-6aa2-4739-944a-6d04b67ccd6c J4 independent (did not sculpt)
  fix_agent: 74979849-9390-4a43-953b-70648e84b267 F1
  rejudge_agent: 37b9b51a-47dd-486c-a4d7-53647e27f81f RJ independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001372 — Cooper, Robert Lafayette, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round awaiting re-judge).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1889-91 Robert Lafayette Cooper House: two-story wood-frame Queen Anne, roughly rectangular, gable sections projecting from hipped roof, two octagonal cupolas, elaborately decorated porch with octagonal corner section. NPS PDFs placeholders; web extract only, no photos viewed; siding color inference (pale).

## Match decision

Chosen GERS `4312fe5b-67fb-4226-a5e9-0ab8cb6b3a37` v1. score 90.0 point-in-footprint, dist 0.0m, area 157.0m2, margin 76.6; identity strong.
Anchor = footprint ring vertex-mean (-84.0304544, 35.08713075), never the NRHP point [-84.03043468999994, 35.08710078100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.9x11.3 m frame (u at 48.9 deg), roof/massing per evidence.
2. Openings/features: bay rhythm, doors/windows per evidence; unseen elevations follow documented rhythm.
3. Refinement: porch/tower/cupola/chimneys/cornice as documented; ornament simplified.
5. Fix round (stage-5, judge largest discrepancy): single dormer replaced by south+north cross-gable sections projecting through the hipped roof (documented plural gable sections; positions inferred); two octagonal cupolas integrated on curb flashing + cornice + finial; solid octagonal porch-corner cylinder replaced by open corner section (deck, columns, railing, octagonal hipped roof). Hip block/windows/porch columns/chimney/band/steps retained from stage-3.

Eave 6.8m, hip ridge 10.2m, cupolas to ~11.4m inferred two stories; no Overture height. Gaps/inference flagged above. Mapillary not used.

## Judge reviews

# Independent judge review — cherokee/90001372

Judge: NC independent judge J4 (did not sculpt this model). Local only; no GitHub.
Method: read SKILL.md judge loop and NC BRIEF judge section, README.md and sculpt.py, rendered candidate.gltf and rounds/stage-1.gltf with pipeline/render_gltf_png.py, and compared against the evidence stated in the README (real NPS text+photos only for hyde/77000110, viewed in cache-ncF; others text-only/substitute extracts, no nomination photos). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Two octagonal cupolas sit as small capped cylinders on the rear hip roof and the octagonal porch corner is a solid cylinder blocking the porch; documented gable sections projecting from the hipped roof are reduced to one dormer.
footprintProblem: none

## Critique

Evidence: NPS PDFs placeholders; web extract only, no photos, siding color inferred pale. Identity/footprint are strong (score 90.0, point-in-footprint, 157.0 m2) and the two-story rectangular hip-roof house, porch, steps and regular sash rhythm are broadly right. Front bay rhythm is muddled (three lower windows plus door, four upper), porch decoration is absent, chimney is generic, and cupola placement/base integration is not evidenced. Pale wood palette is plausible but unverified.

## Regression and detail check

Regression/detail: stage-1 hip-roof block retained; cupolas/porch/dormer add Queen Anne identity but cupola and porch-corner forms are crude complexity. Windows stay regular and non-overlapping; silhouette has cupolas, not spires/statues, but projecting gables are missing.

Independence: J4 did not sculpt this building and made no sculpt.py edits; this JUDGE.md is the only file written for this ref.

## Independent re-judge (RJ, stage-5 fix round)

Judge: NC independent re-judge RJ (did not sculpt/fix this model; no sculpt.py edits). Local only, no GitHub. Method: read README.md, JUDGE.md and sculpt.py; rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf with pipeline/render_gltf_png.py; regression-checked stage-5 against stage-3. Evidence text-only (web extract; NPS PDFs placeholders, no photos, siding colour inferred). Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/3/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: Front bay rhythm remains muddled (three lower windows plus offset door, four upper windows plus gable window) and documented elaborate porch decoration is still absent beyond the open octagonal corner, columns and railing; cupola/cross-gable positions are inferred.
footprintProblem: none

Critique: Largest discrepancy from stage-3 is fixed: south and north cross-gable sections now project through the hipped roof replacing the single dormer, both octagonal cupolas sit integrated on curb/cornice/finial, and the solid porch-corner cylinder is now an open corner section with deck, columns, railing and octagonal roof, all legible in render. Two-storey rectangular hip-roof massing and strong point-in-footprint identity (score 90.0, 157.0 m2) retained. Pale wood palette plausible but unverified, capping materials.
Regression vs stage-3: no regression — hip block, regular windows, porch columns, chimney, band and steps retained; windows regular/non-overlapping; cupola finials are finials, not spires/statues.
