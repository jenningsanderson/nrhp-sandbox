---
nrhp_ref: '83000170'
name: Greene, Peter, House
state: rhode-island
county: Kent
city: Warwick
address: 1124 W. Shore Rd.
gers_id: ca144a81-e04b-4e83-9245-fead93e33565
overture_version: 4
status: held
lon: -71.37532368
lat: 41.71558227
eave_height_m: 6.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000170
sculpt: sculpt.py
anchor:
  lon: -71.37532368
  lat: 41.71558227
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b7fc76c803d851c035ac4e7397db44406e47dd7305d851c06f5c6b949adb44403e78edd206d851c0e7acaaf298db4440bccd1b2705d851c042bc64d295db4440b7fc76c803d851c035ac4e7397db4440
  bbox:
  - -71.3754165
  - 41.7155097
  - -71.3752309
  - 41.7156549
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive/reassigned/merged-or-partial-complex identity per
  README match decision; ships held with quality noted
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; assumptive/reassigned/merged-or-partial-complex identity
    per README match decision; ships held with quality noted
  sculptor_agent: bdab2d94-38d9-4f62-887f-80dd0d493d46
  judge_agent: d5fbd23d-7d12-4889-9d9d-e1f3816f759c
  fix_agent: b2bbecf1-516b-44dd-af04-f8d7928de7fe
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 83000170 — Greene, Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- ca.1751 Colonial, rectangular 2.5-story gable-roofed timber-framed shingle-covered, brick center chimney, fieldstone foundation, one-story rear ell, five-bay southwest facade unornamented central doorway. Photo ph-1 facing north: dark shingle walls white trim, SW facade 5 bays, SE gable end 2 bays + attic, light centre chimney, 1-story ell/porch at rear SE.

## Match decision

Chosen ca144a81 score 20.4 dist 19.6m area 118.8m2, nearest footprint <=25m; 13.5x8.9m NW-SE rectangle converging with SW 5-bay facade on West Shore Rd bend. Rejected c090fef9 (12.1, 27.9m, 22.8m2 shed), f91c2c9d (10.7, 29.3m), fa095fba (2.1, 37.9m). Assumptive nearest, identity provisional; rear ell absent from footprint.
Chosen GERS ca144a81-e04b-4e83-9245-fead93e33565 (Overture version 4, score 20.4,
dist 19.6m, area 118.8m2). Anchor = footprint ring vertex-mean
(-71.37532368, 41.71558227), never the NRHP point (-71.37548165899995, 41.71538320500008).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/ridge 8.9m from 2.5 stories + photo; Overture h5.63 ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. No Mapillary
used (NPS photos sufficient).

## Stage 5 (judge fix, 2026-12-30)

Addressing JUDGE.md HELD 3.00: dark shingle wall (0.26,0.23,0.20) now
written as baseColorFactor with near-white texture, so render is dark
with white trim surrounds and lighter roof/foundation contrast; rear ell
shrunk (2.2..6.4 x 4.5..7.4, eave 2.9, ridge 4.2) reducing projection
beyond footprint, with ell awning roof + posts from photo; fieldstone
foundation band. Regression check vs stage-3: five-bay/2-bay regular sash
and centre chimney unchanged. Saved `rounds/stage-5.gltf` (= candidate),
rendered `render.png`, verified `uv run python sculpt.py` exit 0.
Not implemented: identity/footprint re-verification (provisional 19.6 m
match retained; ell is documented but absent from footprint, so a reduced
projection remains and is documented here). Awaiting independent
re-judge; no new score claimed.

## Judge reviews

# Judge review — 83000170 Greene, Peter, House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + photos in cache-kent-5, README/sculpt.py, and
`judge-render.png` rendered from `candidate.gltf` (= rounds/stage-3)
with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Final scores: 3.5/3.5/3/2.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Dark shingle walls render pale beige, and 1-story rear ell projects wholly beyond the footprint on a provisional 19.6m match
footprintProblem: partial

## Per-category justification
- Massing/roof 3.5: 2.5-story gable main 13.6x8.9 eave6/ridge8.9 + 1-story rear ell matches Sec.7/photo; ell position/size inferred beyond footprint.
- Openings/bays 3.5: Five-bay SW facade, SE gable 2 bays+attic, regular sash as photo; rear sparse.
- Features 3: Center chimney, plain central door, steps correct; ell porch/awning in photo simplified to gable block.
- Materials/color 2.5: Palette wall 0.30 dark but render beige — identity-defining dark shingle + white trim contrast lost; roof/wall values too close.
- Footprint fit 2.5: Main rectangle fits 13.5x8.9 footprint, but score20.4/dist19.6 assumptive and ell u1.5..6.8/v4.5..8.3 outside footprint.

## Identity assessment
Provisional nearest-footprint identity; size/orientation converge, identity not confirmed.

## Regression/detail check
Regular windows, chimney silhouette correct; no regression, materials/render mismatch is main defect.

## Concrete fix instructions
1. Fix wall material so dark shingle renders dark with white trim; verify identity/footprint, pull ell inside or document projection; add ell awning.

Retry verification (2026-12-30): prior JUDGE.md found complete (not partial); independent re-check of README/sculpt.py, cache-kent-5 photo ph-1, and regenerated `judge-render.png` from current `candidate.gltf` confirms scores/verdict above unchanged.

## Re-judge (stage-5, 2026-12-30, independent)

Re-judged stage-5 `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
against prior JUDGE/README/sculpt.py, cache-kent-5 nomination text/photos, and
regenerated `judge-render.png` via `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Rear ell still projects wholly beyond the footprint on a provisional 19.6m match, despite reduced size
footprintProblem: partial

Per-category: Massing/roof 3.5: 2.5-story gable main plus subordinate 1-story ell. Openings/bays 3.5: five-bay SW facade, SE gable 2 bays+attic, regular sash. Features 3.5: centre chimney, plain door/steps, ell awning+posts now present. Materials/color 3.5: dark shingle walls now render dark with lighter roof/trim contrast, fixing stage-3 identity loss. Footprint fit 2.5: main fits rectangle but identity provisional (19.6m) and documented ell absent from footprint.
Regression check: Regular windows/chimney silhouette preserved; materials fix is not a regression. Footprint gate (<3) alone holds it.
