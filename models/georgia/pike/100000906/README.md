---
nrhp_ref: '100000906'
name: New Hebron Baptist Church
state: georgia
county: pike
city: Concord
address: 570 New Hebron Church Rd.
gers_id: 8a214a72-262a-4b6f-b657-611ae480818a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; score30 dist43.6 polygon overlap
lon: -84.4900597
lat: 33.10149272
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000906
sculpt: sculpt.py
anchor:
  lon: -84.4900597
  lat: 33.10149272
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004e017a2b5c1f55c047640e38018d4040ca30934d5e1f55c071b5a915018d4040f4812e2b5e1f55c07f5b66c7fc8c40401184d0e65d1f55c07f5b66c7fc8c404089e5e0e35d1f55c0736b2d27fc8c4040c5909c4c5c1f55c0d8a66730fc8c404083cf204f5c1f55c03162fab9fc8c4040e9ae36105c1f55c07f5b66c7fc8c40404e017a2b5c1f55c047640e38018d4040
  bbox:
  - -84.4901308
  - 33.1014451
  - -84.4899941
  - 33.1015997
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; score30 dist43.6 polygon overlap
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000906 — New Hebron Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1908 single-story white clapboard front-gable church, 33x48 ft, standing-seam tin roof, 30 brick piers, 4/4 windows (3 each east/west), two six-panel south doors, 1958 brick/CMU south porch with gabled portico on four square wood columns, brick steps, louver in portico gable, small brick chimney on ridge 12 ft from north gable, single north utility door. Photos embedded in Text PDF; Photos PDF not digitized (placeholder).

## Match decision

Chosen GERS `8a214a72-262a-4b6f-b657-611ae480818a` v4, score 30.0, dist 43.6 m,
area 196.8 m², sources OpenStreetMap, Microsoft ML Buildings, margin 30.0.
score 30.0, dist 43.6 m, area 196.8 m2, margin 30.0; polygon-overlap 1.00 of footprint and 12.7x17.1 m outline (main block + south porch notch) converge with 33x48 ft church + porch, so sculpted despite point offset; identity_held flag for score<34/dist>25 m.
Anchor = footprint ring vertex-mean (-84.49005970, 33.10149272), never the NRHP point
(-84.48953487661342, 33.10163480627128).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 3.6 m / total 6.8 m. Eave 3.6m/ridge 6.8m from 33 ft width, high-pitched roof and photo/text proportion; Overture height 3.57m is eave-like, not ridge.
Palette WALL [0.92, 0.9, 0.85, 1] / ROOF [0.55, 0.57, 0.58, 1] / ACCENT [0.25, 0.28, 0.3, 1],
texture clapboard, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 100000906 (Georgia j-ga11, independent judge, local only)

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 12 m-wide main block against the documented 33x48 ft (10.1x14.6 m) church, on an identity_held footprint (score 30, dist 43.6 m) whose width does not converge with the text
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

Single-story front-gable mass, standing-seam-grey roof, three 4/4 windows each side, two south doors, north utility door, 1958 south porch on four columns with gabled portico/louver, steps and ridge chimney are all present in kind. But the block is stretched to the 12.7 m footprint width, brick piers/porch pad render as a solid dark-slate slab (accent palette, not brick), porch columns are spindly and the steps over-wide, and gable windows front/rear are not documented. White clapboard/tin palette is otherwise right. Footprint polygon-overlap/size convergence is suggestive, not identity-secure, so footprint fit is capped.
Regression/detail check: side windows regular and evenly spaced; chimney is a chimney (no spire/statue confusion), portico louver present, no signage invented. Stage-3 porch/chimney additions add no undocumented complexity beyond the gable windows and solid foundation slab.

## Re-judge rj-ga11 (independent re-judge, separate from sculptor/fixer, LOCAL ONLY)

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: identity_held footprint (score 30, dist 43.6 m) remains unproven, and the now-documented 10.1x14.6 m block sits inside a wider 12.7 m outline
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified byte-identical to rounds/stage-5.gltf; rendered candidate and stage-3 with pipeline/render_gltf_png.py and compared against nomination Section 7/photos cache-ga11 and stage-3 for regression. Sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

Stage-5 fix verified: main block narrowed to documented 33x48 ft, undocumented gable windows removed, discrete piers replace the solid slab, porch columns/steps better scaled. Front-gable white clapboard mass, tin-grey roof, 3 windows each side, two south doors, north utility door, 1958 porch/portico/louver and ridge chimney read correctly vs Section 7/photos embedded in Text PDF (Photos PDF not digitized). Deductions: 25 pier boxes not the documented 30 and piers/porch pad render roof-grey, not brick/CMU; porch roof geometry is awkward in render. Footprint identity is not cured by the geometry fix, so footprint fit stays 2 and the model cannot pass; no leaveOffMap — polygon-overlap 1.00 + size convergence make it publishable as held with the flag.

Regression/detail check: Regression vs stage-3: narrower block and discrete piers are evidence-based improvements, no new complexity; side windows regular, chimney is a chimney (no spire/statue), louver present, no signage invented.
