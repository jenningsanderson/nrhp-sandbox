---
nrhp_ref: '98001484'
name: Ritch--Carter--Martin House
state: georgia
county: wayne
city: Odum
address: Jct. of US 341, GA 27, and Tillman St.
gers_id: d2056bc6-2d07-441f-957a-2376cccaab48
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.02559333
lat: 31.66391117
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001484.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001484.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001484
sculpt: sculpt.py
anchor:
  lon: -82.02559333
  lat: 31.66391117
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000089997d1ea38154c0faf19716f5a93f40e9d500a5a18154c0a20e2bdcf2a93f408ae76c01a18154c0b79a75c6f7a93f40f30181cea48154c0b4ca4c69fda93f4016bebed6a58154c01dc87a6af5a93f404d672783a38154c0d88349f1f1a93f4089997d1ea38154c0faf19716f5a93f40
  bbox:
  - -82.025747
  - 31.663848
  - -82.025452
  - 31.664023
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001484 — Ritch--Carter--Martin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

c.1915 two-story wood-frame Georgian House / Neoclassical Revival, square main plan, hipped roof, full-height entry porch with lower full-width porch on one-story columns/piers, slender round Tuscan columns at upper entry porch, decorative shingle pediment, trabeated first/second entrances, 1/1 windows, brick pier foundation, one interior chimney, rear kitchen addition. Photos 2-3 viewed.

## Match decision

Chosen GERS `d2056bc6-2d07-441f-957a-2376cccaab48` v2, score 34.0, dist 6.0 m,
area 300.3 m², sources OpenStreetMap, Microsoft ML Buildings, margin 18.4.
score 34.0, dist 6.0 m, area 300.3 m2, margin 18.4; outline = 14.7 m square main block + east rear addition, converging with Georgian square plan.
Anchor = footprint ring vertex-mean (-82.02559333, 31.66391117), never the NRHP point
(-82.02544318899999, 31.66399307900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -23.4°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 7.2 m / total 10.6 m. Eave 7.2m/hip 10.6m from two-story, 10 ft ceilings; Overture height 6.06m near eave.
Palette WALL [0.9, 0.88, 0.82, 1] / ROOF [0.32, 0.31, 0.3, 1] / ACCENT [0.55, 0.32, 0.26, 1],
texture clapboard, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 98001484 (Georgia j-ga11, independent judge, local only)

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: full-height entry porch with lower full-width (and side-wrapping) porch in Photos 1-2 reads as a shallow front shed roof with a small upper deck, and the rear kitchen addition dominates the render
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

Two-story square Georgian main block with hipped roof, lower full-width porch on columns/piers, upper entry porch with slender columns and pediment, trabeated first/second entrances, 1/1 windows, interior chimney and rear kitchen addition match Section 7/Photos 1-4 in kind; white clapboard/dark roof/brick accent palette is right. Deductions: porch does not wrap the side as photographed, decorative shingle pediment is a plain pyramid, upper-porch columns/deck are under-scaled, addition hip roof/form is generic, front orientation inferred north. Footprint score 34/dist 6.0 m with square-plus-addition outline converging with the text, so fit is adequate but not secure.
Regression/detail check: five-bay front rhythm regular, chimney present, pediment is a pediment not a spire/statue, no signage/dormers invented. Stage-3 porch/rail/pediment additions are evidence-based; porch wrap and upper-porch scale are the fix, not ornament.

## Re-judge rj-ga11 (independent re-judge, separate from sculptor/fixer, LOCAL ONLY)

Final scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: rear kitchen addition still dominates the render and windows render brick-red from the accent palette against the white clapboard house in Photos 1-2
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified byte-identical to rounds/stage-5.gltf; rendered candidate and stage-3 with pipeline/render_gltf_png.py and compared against nomination Section 7/photos cache-ga11 and stage-3 for regression. Sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

Stage-5: porch now wraps the side with brick piers/one-story columns and rails, lower full-width porch deepened, upper entry porch widened with slender Tuscan columns, rail and gabled decorative-shingle pediment (not pyramid), addition lowered. Square Georgian main block, hipped roof, trabeated first/second entrances, 1/1 windows and interior chimney match Section 7/Photos 1-4 in kind; white/dark palette right apart from window colour. Footprint score 34/dist 6.0 m with square-plus-addition outline converging, fit adequate not secure; front orientation inferred north.

Regression/detail check: Regression vs stage-3: porch wrap/upper-porch scale/addition lowering are photo-based, five-bay front rhythm regular, chimney present, pediment is a pediment not a spire/statue, no signage/dormers invented.
