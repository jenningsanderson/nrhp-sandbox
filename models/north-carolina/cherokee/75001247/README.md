---
nrhp_ref: '75001247'
name: Walker's Inn
state: north-carolina
county: cherokee
city: Andrews
address: S of Andrews on SR 1505 off SR 1393 and NC 19
gers_id: 5b81a549-6e91-43a9-aed5-3e8b77f198a1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held borderline score 33.9<34
lon: -83.8046158
lat: 35.193086050000005
eave_height_m: 6.0
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001247
sculpt: sculpt.py
anchor:
  lon: -83.8046158
  lat: 35.193086050000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002b4366787df354c0e95784acb8984140d10836ae7ff354c0b9b94269b9984140fa28232e80f354c06eb8d969b5984140546353f87df354c09e561badb49841402b4366787df354c0e95784acb8984140
  bbox:
  - -83.8046985
  - 35.1930138
  - -83.8045331
  - 35.1931583
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity_held borderline score 33.9<34
  sculptor_agent: 133097a7-0288-4fa5-a26a-ad4dbf7b8fd7 ncF
  judge_agent: b574e50a-6aa2-4739-944a-6d04b67ccd6c J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001247 — Walker's Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Walker's Inn c.1840-44: two-story five-bay house, three right bays log, two left frame, board-and-batten siding, logs partially exposed front under double porch, irregular front windows. NPS PDFs placeholders; substitute web extract (Wikipedia/inn history), no nomination photos viewed. Front taken as south (-v) inference.

## Match decision

Chosen GERS `5b81a549-6e91-43a9-aed5-3e8b77f198a1` v4. BORDERLINE identity_held: score 33.9 (just below 34), dist 6.1m, area 173.4m2, margin 23.4 over next; nearest plausible house footprint at junction; sculpted flagged.
Anchor = footprint ring vertex-mean (-83.8046158, 35.193086050000005), never the NRHP point [-83.80447410799997, 35.19316173100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.5x13.8 m frame (u at -11.6 deg), roof/massing per evidence.
2. Openings/features: bay rhythm, doors/windows per evidence; unseen elevations follow documented rhythm.
3. Refinement: porch/tower/cupola/chimneys/cornice as documented; ornament simplified.

Eave 6.0m, ridge 8.3m inferred two stories; Overture height 3.80m rejected as eave-only/underestimate. Gaps/inference flagged above. Mapillary not used.

## Judge reviews

# Independent judge review — cherokee/75001247

Judge: NC independent judge J4 (did not sculpt this model). Local only; no GitHub.
Method: read SKILL.md judge loop and NC BRIEF judge section, README.md and sculpt.py, rendered candidate.gltf and rounds/stage-1.gltf with pipeline/render_gltf_png.py, and compared against the evidence stated in the README (real NPS text+photos only for hyde/77000110, viewed in cache-ncF; others text-only/substitute extracts, no nomination photos). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Documented five-bay, three-log/two-frame front is not legible: front shows four windows plus door below and four above, and exposed logs are a solid dark band across the right half rather than log construction under the double porch.
footprintProblem: unsure-match

## Critique

Evidence: NPS PDFs placeholders; substitute web/inn-history extract only, no nomination photos, front orientation inferred. Two-story gabled massing, full-width double porch with regular columns, steps and irregular front windows broadly fit. Openings on side/rear are generic regular pairs. Features: double porch is present but as heavy flat slabs; two end chimneys are not in the cited evidence. Pale wood/board-and-batten palette is plausible but does not distinguish log vs frame bays. Footprint plan area matches 173.4 m2, but match score 33.9 is just below threshold at 6.1 m, so identity remains held despite large margin.

## Regression and detail check

Regression/detail: stage-1 house volume retained; porch/window additions improve identity, windows remain regular rectangles with intentional front irregularity. No silhouette regression; chimneys and dark log band are complexity/detail without sufficient evidence.

Independence: J4 did not sculpt this building and made no sculpt.py edits; this JUDGE.md is the only file written for this ref.
