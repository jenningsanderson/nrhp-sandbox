---
nrhp_ref: '83000174'
name: Indian Oaks
state: rhode-island
county: Kent
city: Warwick
address: 836 Warwick Neck Ave.
gers_id: c655ba91-2064-48d0-9642-564b84c71b1d
overture_version: 2
status: held
lon: -71.37677856
lat: 41.6813893
eave_height_m: 9.5
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000174
sculpt: sculpt.py
anchor:
  lon: -71.37677856
  lat: 41.6813893
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005508f53e1fd851c09d81919735d7444049b3c3a920d851c06d36fba82bd7444091de26921ed851c0674bb1fe2ad74440e5b10bab1dd851c0a5225f5331d744406fa186ca1ad851c07057546930d7444005227a0819d851c03470f6bd3cd74440a4b1acea1bd851c0fefad7a83dd74440f8567fdf1ad851c0d1d3dbfa44d74440b04225091dd851c0e8fb04ab45d7444097fa1e9a1ed851c0187728af3ad74440b5a338471dd851c018edf1423ad7444068a730001ed851c044f4103235d744405508f53e1fd851c09d81919735d74440
  bbox:
  - -71.3769936
  - 41.6809996
  - -71.3765279
  - 41.6818136
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive/reassigned/merged-or-partial-complex identity per
  README match decision; ships held with quality noted
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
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

# 83000174 — Indian Oaks

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Indian Oaks/Aldrich Estate 1899-1911 Carrere & Hastings: large stone French Renaissance mansion, main block 2 stories + tall slate hip roof with 3rd story/garret, 7 bays broad entrance front west with projecting end pavilions flanking 1-story 5-bay limestone entrance block (paired Ionic pilasters, central arched entrance Ionic columns/segmental pediment, dentil entablature, roof balustrade), 2.5-story hip-roofed 4-bay side wings via 2-story connecting bays, segmental/arched 2nd-story windows breaking eaves, random-coursed rough ashlar, limestone quoins/stringcourses/surrounds; east bay facade 9 bays, 3-bay limestone loggia engaged Tuscan columns/balustrade. Photo ph-1 bay/east facade facing SW: steep slate hip, dormers, chimneys, loggia arches. Estate outbuildings (gate lodge, stable/carriage/tower, boathouse, caretaker) not modelled.

## Match decision

Chosen c655ba91 score 45.7 dist 24.3m area 1494.4m2 named 'Aldrich Mansion' in Overture, polygon-overlap 1.00; name/size/height (h11.27) convergence decisive vs b9fc392d (30.0, 5603m2 merged seminary complex S) and 064aa113 (30.0, 1441m2 school buildings). Complex partial: mansion only, outbuildings flagged not modelled.
Chosen GERS c655ba91-2064-48d0-9642-564b84c71b1d (Overture version 2, score 45.7,
dist 24.3m, area 1494.4m2). Anchor = footprint ring vertex-mean
(-71.37677856, 41.68138930), never the NRHP point (-71.37643582127687, 41.681951280583796).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.5m/hip top 14.8m from 2 stories + tall slate hip with 3rd story/garret + photo; Overture h11.27 ML under-read of ridge.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. No Mapillary
used (NPS photos sufficient).

## Stage 5 (judge fix, 2026-12-30)

Addressing JUDGE.md HELD 2.90: main block deepened (-10..3) with taller
hip (top 15.2); connecting wings recessed (-8..1) and end pavilions
projecting (-9.5..2.5, eave 8.6); 7-bay west and 9-bay east arched
rhythms densified both floors, 4-bay wings + pavilion bays, dormer rows
increased; limestone quoins at main corners, stringcourses, entrance
pilasters/columns and loggia Tuscan columns; ashlar wall baseColorFactor
written, slate roof, dark arched sash. Regression check vs stage-3:
regular arched rhythm, dormer/chimney types preserved, no invented
ornament beyond documented limestone trim. Saved `rounds/stage-5.gltf`
(= candidate), rendered `render.png`, verified `uv run python sculpt.py`
exit 0. Not implemented: porte-cochere, dentils/segmental pediment,
stone colour variation, estate outbuildings (still flagged); dormer
windows use limestone accent. Awaiting independent re-judge; no new
score claimed.

## Judge reviews

# Judge review — 83000174 Indian Oaks

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + photos in cache-kent-5, README/sculpt.py, and
`judge-render.png` rendered from `candidate.gltf` (= rounds/stage-3)
with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Final scores: 3/2.5/2.5/3/3.5 = 2.90
Verdict: HELD
Largest discrepancy: Mansion renders as a long low bar with largely blank walls — projecting pavilions, arched loggia/entrance and dormer rhythm barely read
footprintProblem: partial

## Per-category justification
- Massing/roof 3: Main+wings+entrance/loggia/terrace, hip roofs eave9.5/top14.8 in code; 92m length vs 11m depth makes wings/main indistinguishable, no projecting end pavilions/connecting bays.
- Openings/bays 2.5: Arched windows/dormers in code but sparse/invisible in render, 7-bay west/9-bay east rhythm and segmental 2nd-story windows breaking eaves not legible.
- Features 2.5: Entrance block, loggia arches, balustrade rails, chimneys, dormers present as blocks; Ionic/Tuscan columns, quoins/stringcourses, porte-cochere detail absent.
- Materials/color 3: Ashlar texture, slate hip, limestone trim palette correct in principle; render uniform tan, stone variation absent.
- Footprint fit 3.5: Named Aldrich Mansion, polygon overlap, terrace slab in footprint; estate outbuildings/seminary additions omitted (flagged), depth/terrace approximate.

## Identity assessment
Confident mansion identity by name/size; complex-partial estate model, not wrong footprint.

## Regression/detail check
Windows regular where placed, dormers/chimneys correct type; defect is under-detail/scale, not over-complication or spire confusion.

## Concrete fix instructions
1. Project end pavilions + connecting bays, densify arched bays/dormers to photo rhythm, deepen main block, limestone quoins/stringcourses, taller-reading hip roof.

Retry verification (2026-12-30): prior JUDGE.md found complete (not partial); independent re-check of README/sculpt.py, cache-kent-5 photo ph-1, and regenerated `judge-render.png` from current `candidate.gltf` confirms scores/verdict above unchanged.

## Re-judge (stage-5, 2026-12-30, independent)

Re-judged stage-5 `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
against prior JUDGE/README/sculpt.py, cache-kent-5 nomination text/photos, and
regenerated `judge-render.png` via `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Mansion still renders as a long low bar: pavilion projection, dormer rhythm and arched bays barely read at model scale
footprintProblem: partial

Per-category: Massing/roof 3: deepened main, recessed wings, projecting pavilions and taller hip in code, but hierarchy weak in render and terrace slab reads detached. Openings/bays 3: 7-bay west/9-bay east arched rhythms densified, wing east upper-only, pavilions single-bay. Features 3: quoins/stringcourses/entrance+loggia columns/balustrades; no porte-cochere, dentils or segmental pediment, dormers tiny. Materials/color 3.5: ashlar tan, slate hip, limestone accent. Footprint fit 3.5: named Aldrich Mansion overlap, mansion only with estate outbuildings omitted/flagged.
Regression check: Arched rhythm regular, dormer/chimney types preserved, no invented ornament; defect remains under-reading scale/detail, not over-complication.
