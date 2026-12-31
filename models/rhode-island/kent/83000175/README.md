---
nrhp_ref: '83000175'
name: Rhode Island State Airport Terminal
state: rhode-island
county: Kent
city: Warwick
address: 572 Occupasstuxet Rd.
gers_id: 03104e4b-5ae9-41a5-b630-06e30c16586f
overture_version: 1
status: held
lon: -71.42846005
lat: 41.73213037
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000175
sculpt: sculpt.py
anchor:
  lon: -71.42846005
  lat: 41.73213037
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000006f6984869db51c0b44afac5b6dd4440be71ad516adb51c03dd2e0b6b6dd444023ade75a6adb51c03d9e961fb8dd4440dada0c816ddb51c0437573f1b7dd4440759fd2776ddb51c043a9bd88b6dd4440f77a52816edb51c0cc30a479b6dd4440df217b736edb51c0cd7e935cb4dd4440ee9cc13a69db51c0b598e9a8b4dd444006f6984869db51c0b44afac5b6dd4440
  bbox:
  - -71.4286197
  - 41.7320667
  - -71.4282977
  - 41.7321815
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive/reassigned/merged-or-partial-complex identity per
  README match decision; ships held with quality noted
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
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

# 83000175 — Rhode Island State Airport Terminal

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1932-33 Jackson Robertson & Adams, stucco masonry flat-roofed rectilinear blocks symmetrically arranged: 2-story central block truncated front corners breaking forward/rising above 1-story central mass flanked by slightly shorter 1-story wings; control tower semi-hexagonal end facing airfield south behind 2-story block rising slightly above; tubular steel roof railings, blue-green stringcourse bands vs cream stucco, main entrance 2-story stepped archivolt bands flanking recessed doorway, band of windows at top, stepped parapet, recessed vertical panels tying 1st/2nd windows, untrimmed punched metal sash. Photo ph-1 facing SE: entrance block left, wings right, railings, lettering band (plain band modelled).

## Match decision

Chosen 03104e4b score 24.1 dist 15.9m area 262.7m2, nearest footprint <=25m; 26.7m E-W outline with north central protrusion converging with symmetrical wings + forward central block, boundary 140ft wide in text. Rejected de2be926 (0, 40.3m, 744.7m2 hangar-scale W), afd55df8/1d1f1578/ba8179e1 (0, 63-106m, 975-1134m2 airport buildings). Assumptive nearest, identity provisional; south tower absent from footprint, modelled projecting south.
Chosen GERS 03104e4b-5ae9-41a5-b630-06e30c16586f (Overture version 1, score 24.1,
dist 15.9m, area 262.7m2). Anchor = footprint ring vertex-mean
(-71.42846005, 41.73213037), never the NRHP point (-71.42851366999997, 41.73192584800006).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Wing eave 4.2m, central eave 8.2m, tower top 9.4m from 1/2 stories + photo; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. No Mapillary
used (NPS photos sufficient).

## Stage 5 (judge fix, 2026-12-30)

Addressing JUDGE.md HELD 3.20: semi-hexagonal tower refit smaller
(v to -8.7, top 9.2) reducing projection beyond footprint; recessed
vertical accent panels added tying wing windows and central-block
1st/2nd-story windows; archivolt bands widened with outer step, stepped
parapet tiers with accent border around plain lettering band; wings
re-spaced to 3 bays each; cream stucco baseColorFactor written with
stronger blue-green accent and dark sash. Regression check vs stage-3:
symmetrical wings/central block/tower preserved, no invented lettering.
Saved `rounds/stage-5.gltf` (= candidate), rendered `render.png`,
verified `uv run python sculpt.py` exit 0. Not implemented: identity
re-verification (provisional 15.9 m match retained; tower documented but
absent from footprint, reduced projection documented here); lettering
remains plain band. Awaiting independent re-judge; no new score claimed.

## Judge reviews

# Judge review — 83000175 Rhode Island State Airport Terminal

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + photos in cache-kent-5, README/sculpt.py, and
`judge-render.png` rendered from `candidate.gltf` (= rounds/stage-3)
with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Semi-hexagonal tower projects beyond footprint on provisional match, and entrance archivolt/parapet detail is lost in messy render triangulation
footprintProblem: partial

## Per-category justification
- Massing/roof 3.5: Symmetrical flat-roof wings, 2-story truncated-corner central block, south tower matches Sec.7; proportions/depth approximate, central mass/wings merge.
- Openings/bays 3: Punched sash, top window band, tower windows regular; wing bay count/spacing vs photo approximate, recessed panels absent.
- Features 3.5: Stepped archivolt bands, stepped parapet/lettering band, roof railings, stringcourses present; lettering plain (acceptable), railings thin.
- Materials/color 3.5: Cream stucco + blue-green accent bands correct identity colors; render beige/teal muted, roof grey.
- Footprint fit 2.5: Nearest score24.1/15.9m provisional, 26.7m width fits; tower v-9.8 beyond footprint, depth 15.4 vs footprint ~12.7.

## Identity assessment
Provisional assumptive identity; symmetrical plan/width converge, hangar candidates rejected; not proven wrong.

## Regression/detail check
Windows regular, no invented signage text/spire; triangulation shading is render artifact, not geometry regression.

## Concrete fix instructions
1. Verify identity, refit tower/depth to footprint or document, add recessed vertical panels, strengthen entrance bands/parapet contrast.

Retry verification (2026-12-30): prior JUDGE.md found complete (not partial); independent re-check of README/sculpt.py, cache-kent-5 photo ph-1, and regenerated `judge-render.png` from current `candidate.gltf` confirms scores/verdict above unchanged.

## Re-judge (stage-5, 2026-12-30, independent)

Re-judged stage-5 `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
against prior JUDGE/README/sculpt.py, cache-kent-5 nomination text/photos, and
regenerated `judge-render.png` via `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Semi-hexagonal tower still projects beyond footprint on provisional 15.9m match, and central block cap renders pitched rather than flat-roofed
footprintProblem: partial

Per-category: Massing/roof 3: symmetrical wings/central block/tower preserved and tower reduced, but grey pitched cap contradicts documented flat roofs in render. Openings/bays 3.5: 3 bays per wing, recessed vertical panels tying windows. Features 3.5: widened stepped archivolt, stepped parapet with plain lettering band, railings/stringcourses. Materials/color 3.5: cream stucco with stronger blue-green accent and dark sash. Footprint fit 2.5: provisional assumptive identity, tower documented but absent from footprint.
Regression check: Windows regular, no invented lettering/spire; triangulation shading remains a render artifact. Footprint gate (<3) holds it.
