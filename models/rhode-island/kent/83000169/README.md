---
nrhp_ref: '83000169'
name: Greene, Moses, House
state: rhode-island
county: Kent
city: Warwick
address: 11 Economy Ave.
gers_id: ea45bc31-6b56-49cb-b285-be0a15a6ec92
overture_version: 4
status: held
lon: -71.37045962
lat: 41.7136246
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000169
sculpt: sculpt.py
anchor:
  lon: -71.37045962
  lat: 41.7136246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000043d43373b7d751c00e38013c58db444061ab5f44b6d751c0f82fb54a55db44405074b8b1b4d751c0633c94b256db4440267f411cb5d751c01bb8a8bb57db4440747b4963b4d751c038e5c06158db4440eb94a2f0b4d751c0673513c259db44400219f0e8b5d751c055e4c6e358db4440971de21fb6d751c08520ac6b59db444043d43373b7d751c00e38013c58db4440
  bbox:
  - -71.3705719
  - 41.7135404
  - -71.370385
  - 41.7136767
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive/reassigned/merged-or-partial-complex identity per
  README match decision; ships held with quality noted
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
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

# 83000169 — Greene, Moses, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- ca.1750 Colonial, rectangular 2.5-story gable-roofed timber-frame clapboard/shingle, brick center chimney, stone foundation, late-19th-c. rear ell, five-bay south facade central entrance (veranda removed 1979). Photo ph-1 facing east: SW facade 5 bays, west gable end 2 bays + attic window, centre chimney, white trim on weathered shingle/clapboard.

## Match decision

Chosen ea45bc31 score 33.4 dist 6.6m area 126.6m2, nearest footprint; 11.6x9.3m main block with rear ell notch NE converging with south-facing 5-bay plan. Rejected e26f5e7d (22.7, 17.3m, N-S rectangle NE neighbour, facade would face E/W) and 545e76cd (15.7, 24.3m NW). Assumptive (score <34), identity provisional.
Chosen GERS ea45bc31-6b56-49cb-b285-be0a15a6ec92 (Overture version 4, score 33.4,
dist 6.6m, area 126.6m2). Anchor = footprint ring vertex-mean
(-71.37045962, 41.71362460), never the NRHP point (-71.37061097599997, 41.71368262500005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/ridge 8.8m from 2.5 stories + photo; Overture h6.54 ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. No Mapillary
used (NPS photos sufficient).

## Stage 5 (judge fix, 2026-12-30)

Addressing JUDGE.md HELD 3.10: rear ell lowered/shrunk (eave 3.6, ridge
5.6, ground windows only); west gable-end 2 bays both floors widened and
east gable ground row added, attic retained; brick centre chimney;
weathered wall colour with baseColorFactor written so render differentiates
wall/white trim/dark sash; stone foundation; door pilasters/entablature.
Regression check vs stage-3: five-bay rhythm and regular sash preserved,
ell no longer near-2-story. Saved `rounds/stage-5.gltf` (= candidate),
rendered `render.png`, verified `uv run python sculpt.py` exit 0.
Not implemented: separate shingle-vs-clapboard textures (single clapboard
texture/palette only); provisional match identity unchanged. Awaiting
independent re-judge; no new score claimed.

## Judge reviews

# Judge review — 83000169 Greene, Moses, House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + photos in cache-kent-5, README/sculpt.py, and
`judge-render.png` rendered from `candidate.gltf` (= rounds/stage-3)
with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Final scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Rear ell is modelled as a near-2-story block (eave5.2/ridge7.4) and west gable end renders largely blank despite documented 2 bays + attic
footprintProblem: partial

## Per-category justification
- Massing/roof 3.5: 2.5-story gable main 11.6x9.3 eave6/ridge8.8 + rear ell correct in principle; ell too tall/deep, main depth makes roof read pyramidal in render.
- Openings/bays 3: Five-bay south facade in code regular; gable-end ground windows missing/weak in render, rear/ell sparse.
- Features 3: Center chimney, steps, cornice; chimney uses wall material, no stone foundation distinction, door surround plain (veranda correctly absent, removed 1979).
- Materials/color 3: Weathered tone + white accent in palette but render uniform beige, clapboard/shingle mix not differentiated, chimney not brick.
- Footprint fit 3: Nearest footprint score33.4/6.6m assumptive, main+ell notch converges; identity provisional, ell overfills.

## Identity assessment
Provisional assumptive match; orientation/size converge, rejected neighbours worse; not proven wrong.

## Regression/detail check
Windows regular where present; no spire/statue confusion; defect is omission/ell scale, not over-complication.

## Concrete fix instructions
1. Lower/shrink rear ell, add west gable 2+attic clearly, brick chimney, differentiate shingle/clapboard + white trim in render.

Retry verification (2026-12-30): prior JUDGE.md found complete (not partial); independent re-check of README/sculpt.py, cache-kent-5 photo ph-1, and regenerated `judge-render.png` from current `candidate.gltf` confirms scores/verdict above unchanged.

## Re-judge (stage-5, 2026-12-30, independent)

Re-judged stage-5 `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
against prior JUDGE/README/sculpt.py, cache-kent-5 nomination text/photos, and
regenerated `judge-render.png` via `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Weathered walls render uniform taupe with shingle/clapboard undifferentiated and white trim barely reading; identity remains provisional
footprintProblem: partial

Per-category: Massing/roof 3.5: lowered rear ell (eave3.6/ridge5.6) no longer near-2-story. Openings/bays 3.5: five-bay facade plus west/east gable rows and attic in code, though gable windows are edge-on/weak in render. Features 3: brick centre chimney (partly roof-clipped in render), pilasters/entablature, foundation band; detail plain. Materials/color 3: single taupe wall, admitted no separate shingle/clapboard textures. Footprint fit 3: provisional assumptive 6.6m match, main+ell notch converges.
Regression check: Regular sash preserved, ell scale regression fixed; no spire/over-complication. Chimney triangulation clipping is a render artifact to watch.
