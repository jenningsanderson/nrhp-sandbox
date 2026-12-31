---
nrhp_ref: '83000168'
name: Gorton, Caleb, House
state: rhode-island
county: Kent
city: Warwick
address: 987 Greenwich Ave.
gers_id: 28ba70d6-4077-41cc-a623-87ed02aa5e5a
overture_version: 4
status: finished
lon: -71.4641249
lat: 41.70860205
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000168
sculpt: sculpt.py
anchor:
  lon: -71.4641249
  lat: 41.70860205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cec9e605b3dd51c0dfcfdf3ab5da4440d90f0c7bb5dd51c02c1103b8b4da44405c64f151b5dd51c00a6f6afbb2da44401b78ff69b4dd51c02d173b2bb3da44409ee3ed52b4dd51c040129b34b2da4440d489bac5b2dd51c03969d086b2da4440cec9e605b3dd51c0dfcfdf3ab5da4440
  bbox:
  - -71.4642017
  - 41.7085634
  - -71.4640364
  - 41.7086557
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: bdab2d94-38d9-4f62-887f-80dd0d493d46
  judge_agent: d5fbd23d-7d12-4889-9d9d-e1f3816f759c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 83000168 — Gorton, Caleb, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- ca.1790 Federal, rectangular 2.5-story gable-roofed timber-framed, brick central chimney (45-degree plan, twists parallel above roof), fieldstone foundation, rear ell (kitchen/laundry/garage, later northward extension), aluminum siding over intact frames, five-bay east facade, central Greek Revival entrance with paneled pilasters/entablature. Photo ph-1 facing west: 5 bays both floors, dark window trim, sidelights, centre chimney behind ridge.

## Match decision

Chosen 28ba70d6 score 36.8 dist 3.2m area 99.7m2; notched outline = main block east (11m facade) + rear ell west/north, converging with text plan; margin over 222f1975 (20.3, 19.7m, 137.6m2 west neighbour) and d349d167 (18.2, 21.8m north). Score >=34 with margin; identity accepted, anchor unverified.
Chosen GERS 28ba70d6-4077-41cc-a623-87ed02aa5e5a (Overture version 4, score 36.8,
dist 3.2m, area 99.7m2). Anchor = footprint ring vertex-mean
(-71.46412490, 41.70860205), never the NRHP point (-71.46417113699994, 41.70856027000008).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.0m from 2.5 stories + photo; Overture h6.76 ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. No Mapillary
used (NPS photos sufficient).

## Judge reviews

# Judge review — 83000168 Gorton, Caleb, House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + photos in cache-kent-5, README/sculpt.py, and
`judge-render.png` rendered from `candidate.gltf` (= rounds/stage-3)
with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Final scores: 4/4/3.5/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Central chimney is a plain dark block — documented 45-degree plan twisting parallel above roof is absent — and rear ell/garage is simplified
footprintProblem: none

## Per-category justification
- Massing/roof 4: 2.5-story gable main 11x7m eave6.2/ridge9.0 + lower rear ell matches Sec.7/photo proportions.
- Openings/bays 4: Five-bay east facade both floors, central door+sidelights, gable-end windows, regular rhythm exactly as photo.
- Features 3.5: Greek Revival pilasters/entablature, steps, central chimney, garage door in ell; chimney twist and paneled detail absent.
- Materials/color 3.5: Pale siding, dark roof/trim matches photo dark window trim; chimney near-black not brick, foundation band too dark.
- Footprint fit 3.5: Notched footprint = main east + rear ell, score36.8/3.2m; ell height/garage extent inferred, anchor unverified.

## Identity assessment
Accepted identity, margin over neighbours, plan convergence; not assumptive-wrong.

## Regression/detail check
Regular windows, no regression; silhouette chimney correct, no invented ornament.

## Concrete fix instructions
1. Model chimney twist/brick color if iterating.
2. Refine ell/garage openings from rear photos.

Retry verification (2026-12-30): prior JUDGE.md found complete (not partial); independent re-check of README/sculpt.py, cache-kent-5 photo ph-1, and regenerated `judge-render.png` from current `candidate.gltf` confirms scores/verdict above unchanged.
