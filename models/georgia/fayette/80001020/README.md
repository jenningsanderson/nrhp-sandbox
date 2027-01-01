---
nrhp_ref: '80001020'
name: Fayette County Courthouse
state: georgia
county: fayette
city: Fayetteville
address: GA 85
gers_id: 758b42f1-05ff-439f-af75-da302c67c064
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.45457608
lat: 33.44814387
eave_height_m: 7.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001020
sculpt: sculpt.py
anchor:
  lon: -84.45457608
  lat: 33.44814387
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000064257c7161d55c0b186302361b940407c9a9317191d55c0f84c9b1661b94040eddfab0c191d55c06058fe7c5bb94040e2ef726c181d55c0b35659805bb9404082d0306b181d55c00789fe1a5ab940408f988f5a171d55c05b87591e5ab94040b9173d5c171d55c0bf8e49905bb9404077876fbc161d55c0138da4935bb94040bf64e3c1161d55c04de19c6c5eb94040064257c7161d55c0b186302361b94040
  bbox:
  - -84.4546565
  - 33.4480623
  - -84.4545127
  - 33.4482769
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001020 — Fayette County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 candidate; independent j-ga10 judged stage-3, same-agent re-judge 3.2 HELD (not independent); awaiting independent re-judge. See JUDGE.md.

## Evidence

1825 brick courthouse covered in gray stucco, Carpenter style with 1888 Second Empire clock tower (Bruce & Morgan), curved mansard tower roof with clock faces in gabled dormers, hipped main roof with bracketed cornice, side elevations with center gabled dormers with paired windows, mezzanine/basement added 1965 making three stories. TEXT-ONLY: Photos PDF is 1-page not-digitized placeholder; Mapillary panorama search returned 0. Window rhythm inferred from form/photos description only.

## Match decision

Chosen GERS `758b42f1-05ff-439f-af75-da302c67c064` v4, score 90.0, dist 0.0 m,
area 275.9 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 76.2; footprint main block plus south tower projection matches courthouse-square building.
Anchor = footprint ring vertex-mean (-84.45457608, 33.44814387), never the NRHP point
(-84.45460654399994, 33.44821176900007). Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 7.6 m / total 14.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.62, 0.62, 0.6, 1], ROOF [0.3, 0.3, 0.32, 1],
ACCENT [0.88, 0.86, 0.8, 1], texture stucco. Gaps/inference flagged in evidence
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama searches (250 m) returned 0 for the text-only/ambiguous sites checked
and were not used — NPS text/photos were the evidence (text-only where the
Photos PDF is a not-digitized placeholder, noted above).

## Stage 5 fix (f-ga10, local only)

Judge j-ga10 largest discrepancy addressed: curved mansard as three tapering tiers with gabled clock dormers on three faces, tower brackets, basement window row (text-only). Saved `rounds/stage-5.gltf` (= candidate). Same-agent re-judge (not independent): 3/3/3/3/4 = 3.2, HELD. Remaining largest discrepancy: mansard curvature approximated by tiers; text-only evidence. footprintProblem: none. See JUDGE.md.

## Judge reviews

# Judge — 80001020 Fayette County Courthouse

Independent judge j-ga10 (separate from sculptor), local only. Evidence: nomination
Section 7 text and Photos from cache-ga10 (text-only where the Photos PDF is a
not-digitized placeholder, noted in critique); candidate.gltf rendered with
pipeline/render_gltf_png.py plus a reverse-azimuth render, compared against evidence.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: the defining 1888 Second Empire clock tower is a plain pyramidal cap with no curved mansard, clock faces or gabled clock dormers
footprintProblem: none

Text-only evidence (Photos PDF not digitized). Hipped main roof, stucco walls, tower projection in the footprint and side dormers follow Section 7, and window rhythm is regular. However the tower — the identity feature — lacks mansard curvature, clocks and bracketed cornice detail, and only two window rows read against the three-story (with 1965 mezzanine/basement) description. Regression/detail: no invented signage/statuary; dormers present but X-braced window rendering is not documented.

## Stage-5 re-judge — f-ga10 (same agent as fixer, NOT independent)

Fix applied: curved mansard as three tapering tiers with gabled clock dormers on three faces, tower brackets, basement window row (text-only). Rendered candidate.gltf (= rounds/stage-5.gltf) with pipeline/render_gltf_png.py and compared against cache-ga10 evidence / prior j-ga10 critique. Regression/detail: no new floating elements seen in render; regular windows stay regular.

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: mansard curvature approximated by tiers; text-only evidence
footprintProblem: none

## Independent re-judge — rj-ga10 (separate from sculptor and fixer, local only)

Evidence: cache-ga10 nomination Section 7 text + Photos (text-only where Photos PDF is not-digitized placeholder, noted below); candidate.gltf verified identical to rounds/stage-5.gltf, rendered with pipeline/render_gltf_png.py plus reverse-azimuth render, compared vs evidence and rounds/stage-3.gltf for regression. Rubric: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean >= 3.5, none < 3, footprint >= 3.

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Second Empire clock tower mansard is tiered approximation with no legible clock faces (text-only evidence)
footprintProblem: none

Text-only (Photos PDF not digitized). Hipped roof, gray-stucco walls, tower projection, dormers and basement row follow Section 7; stage-5 tiered mansard with gabled clock dormers improves stage-3 plain pyramid. Window rows still sparse/X-braced, large blank side wall, bracketed cornice weak. Regression/detail: openings regular, no invented signage/statuary; dormers present.
