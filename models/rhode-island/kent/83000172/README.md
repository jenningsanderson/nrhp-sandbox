---
nrhp_ref: '83000172'
name: Greene-Durfee House
state: rhode-island
county: Kent
city: Warwick
address: 1272 W. Shore Rd.
gers_id: de0d361f-dc3f-420e-84a4-1251073cafb6
overture_version: 4
status: held
lon: -71.3794157
lat: 41.71284937
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000172
sculpt: sculpt.py
anchor:
  lon: -71.3794157
  lat: 41.71284937
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000235399bd47d851c01d1abbe93bdb444035c1262147d851c028a897ce3ddb4440a015bdf847d851c0b61ac8693edb44405880006347d851c038f3ab3940db444052e8065449d851c05001309e41db4440870f36864ad851c0c39a6fe93ddb4440235399bd47d851c01d1abbe93bdb4440
  bbox:
  - -71.3795486
  - 41.7127659
  - -71.3793414
  - 41.71294
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: bdab2d94-38d9-4f62-887f-80dd0d493d46
  judge_agent: d5fbd23d-7d12-4889-9d9d-e1f3816f759c
  fix_agent: b2bbecf1-516b-44dd-af04-f8d7928de7fe
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 83000172 — Greene-Durfee House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- ca.1780 late Colonial, rectangular 2.5-story gable-roofed timber-framed, brick center chimney stuccoed above roofline, fieldstone foundation, veranda along front (west) and north sides, rear ell (kitchen), clapboard/aluminum siding, main entrance 4-panel Victorian door sidelights/fluted pilasters centre of five-bay west facade, set back behind small wooden commercial structure. Photo ph-1 facing SE: west facade with 2-story veranda/balcony rail, south gable end, large centre chimney.

## Match decision

Chosen de0d361f score 37.9 dist 2.1m area 183.6m2; outline main block + rear ell SE, set back east of candidate 2b4f2c04 (31.1, 8.9m SW) which converges with the small commercial structure in front described in text - explicit rejection as that structure, not the house. b4caa488 (25.8, 14.2m S) neighbour. Identity accepted; veranda within/near footprint west+north.
Chosen GERS de0d361f-dc3f-420e-84a4-1251073cafb6 (Overture version 4, score 37.9,
dist 2.1m, area 183.6m2). Anchor = footprint ring vertex-mean
(-71.37941570, 41.71284937), never the NRHP point (-71.37947244399999, 41.71277878800004).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.2m from 2.5 stories + photo; Overture h4.63 ML under-read (veranda roof).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. No Mapillary
used (NPS photos sufficient).

## Stage 5 (judge fix, 2026-12-30)

Addressing JUDGE.md HELD 3.20: proper 2-story veranda built (upper west
and north-return columns + veranda roofs at 6.0-6.25 over existing
balcony rails); gable-end ground-floor windows added both ends; door
sidelights, pilasters and entablature added; whiter walls with
baseColorFactor written; fieldstone foundation band. Regression check vs
stage-3: five-bay facade regular, veranda complexity is evidence-based,
centre chimney unchanged. Saved `rounds/stage-5.gltf` (= candidate),
rendered `render.png`, verified `uv run python sculpt.py` exit 0.
Not implemented: fluting detail on pilasters (plain); veranda still
projects west/north beyond footprint as documented feature. Awaiting
independent re-judge; no new score claimed.

## Judge reviews

# Judge review — 83000172 Greene-Durfee House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + photos in cache-kent-5, README/sculpt.py, and
`judge-render.png` rendered from `candidate.gltf` (= rounds/stage-3)
with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Final scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Two-story veranda reads as a flat balcony slab in render and gable ends lack ground-floor windows
footprintProblem: partial

## Per-category justification
- Massing/roof 3.5: 2.5-story gable main 14x10.9 eave6.2/ridge9.2 + rear ell + veranda massing matches Sec.7; main depth/veranda return overlong.
- Openings/bays 3: Five-bay west facade behind veranda regular; gable ends upper-only in code, door sidelights/pilasters absent.
- Features 3.5: West+north veranda columns/rails, large stuccoed center chimney present; no upper veranda roof/columns as photo, commercial front structure correctly omitted.
- Materials/color 3: Pale clapboard/aluminum, muted roof, tan chimney; render beige, fieldstone not distinguished.
- Footprint fit 3: Score37.9/2.1m, main+ell area fits, commercial candidate correctly rejected; veranda projects beyond footprint west/north.

## Identity assessment
Accepted identity with explicit rejection of front commercial structure; not wrong building.

## Regression/detail check
Regular facade windows; veranda rail complexity evidence-based, no window regression; chimney silhouette correct.

## Concrete fix instructions
1. Build proper 2-story veranda (upper columns/roof), add gable ground windows + door sidelights/pilasters, verify veranda footprint extent.

Retry verification (2026-12-30): prior JUDGE.md found complete (not partial); independent re-check of README/sculpt.py, cache-kent-5 photo ph-1, and regenerated `judge-render.png` from current `candidate.gltf` confirms scores/verdict above unchanged.

## Re-judge (stage-5, 2026-12-30, independent)

Re-judged stage-5 `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
against prior JUDGE/README/sculpt.py, cache-kent-5 nomination text/photos, and
regenerated `judge-render.png` via `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Rear/east main wall renders largely blank and the 2-story veranda roofs read as flat slabs on the far side
footprintProblem: partial

Per-category: Massing/roof 3.5: 2.5-story gable main plus rear ell, veranda west+north. Openings/bays 3: five-bay west facade, gable ground+upper both ends, sidelights; rear wall blank in render/code. Features 4: proper 2-story veranda columns/roofs/rails, stuccoed centre chimney, pilasters/entablature. Materials/color 3.5: whiter clapboard, fieldstone band; chimney tan. Footprint fit 3: accepted identity (2.1m, commercial front correctly rejected), veranda projects west/north.
Regression check: Facade rhythm regular, veranda complexity evidence-based; no window/spire regression. Mean below 3.5 pass bar.
