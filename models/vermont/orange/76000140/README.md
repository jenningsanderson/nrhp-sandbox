---
nrhp_ref: '76000140'
name: Congregational Church of Chelsea
state: vermont
county: Orange
city: Chelsea
address: Chelsea Green
gers_id: e26a8cdc-7904-4d62-8192-cb7d0a29ed9e
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; West pavilion now
  reads (paneled double door+sidelights behind columns, three tracery stained-glass windows above, corner
  pilasters/entablature), side 8/8 shuttered + stained-glass rhythm and rear apse detailing match photos
  1-2, clock/belfry/cupola louvers present. Remaining: chosen outline is still merged westward with church
  offset inferred, so footprint fit caps the verdict; steeple tiers are compressed with balustrade illegible,
  pavilion columns weak, and foundation band is black rather than granite.'
lon: -72.44573969375
lat: 43.9887448125
eave_height_m: 7.8
total_height_m: 20.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000140
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; West pavilion
    now reads (paneled double door+sidelights behind columns, three tracery stained-glass windows above,
    corner pilasters/entablature), side 8/8 shuttered + stained-glass rhythm and rear apse detailing match
    photos 1-2, clock/belfry/cupola louvers present. Remaining: chosen outline is still merged westward
    with church offset inferred, so footprint fit caps the verdict; steeple tiers are compressed with
    balustrade illegible, pavilion columns weak, and foundation band is black rather than granite.'
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: chosen outline still merged westward (36.7m long incl. neighbouring massing); church
  modelled in eastern portion, internal offset inferred
sculpt: sculpt.py
anchor:
  lon: -72.44573969375
  lat: 43.9887448125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009733805c871c52c0ce6f986890fe4540cdd3145c871c52c0f12bd67091fe45408f6104438c1c52c01bab837291fe454059c16f438c1c52c0e1140c9d8dfe454020b8ca13881c52c04c55359c8dfe454055585f13881c52c06920f1868ffe4540097c348b861c52c0d4601a868ffe4540097c348b861c52c0b1a4dc7d8efe45408c32761d851c52c0b1a4dc7d8efe45408c32761d851c52c064ab70708efe45408c32761d851c52c0b8955e9b8dfe454098535d1b851c52c0b8955e9b8dfe454086ff7403851c52c0b8955e9b8dfe4540bc9f0903851c52c0ce6f986890fe45409206b7b5851c52c0ce6f986890fe4540def9ea4f871c52c0ce6f986890fe45409733805c871c52c0ce6f986890fe4540
  bbox:
  - -72.446061
  - 43.9886965
  - -72.4456184
  - 43.9888137
publishable: false
---

# 76000140 — Congregational Church of Chelsea

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
3.20/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

United/Congregational Church of Chelsea, two-story clapboard post-and-beam, granite foundation, shallow pedimented gable asphalt roof (Sec.7). West front: pedimented central entrance pavilion projecting ~3ft, paneled double door+sidelights recessed behind two fluted columns in antis, entablature, three large stained-glass windows above, paneled corner pilasters full height. Three-stage steeple from pavilion roof: square clock stage with balustrade, octagonal belfry louvered openings, octagonal louvered cupola bellcast roof+weathervane. Sides four 8/8 shuttered first + four large stained second; rear east 2-story gabled apse wing. Photos 1-2 viewed.

## Match decision

REASSIGNED to detailed Esri footprint e26a8cdc score 19.6 dist 20.4m area 351m2 with main-block+apse-wing plan; named ML blob 190203fb (38.7, 26.3m, 558m2) explicitly rejected as merged/oversize, named a26239cf (72.3m, 102m2) rejected as partial/tower-only footprint south. Anchor = footprint ring vertex-mean (-72.44573969375, 43.9887448125), never
the NRHP point (-72.44631469299998, 43.98880095900006).
Footprint problem: chosen outline still merged westward (36.7m long incl. neighbouring massing); church modelled in eastern portion, internal offset inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 7.8m,
   total 20.5m. Eave 7.8m, shallow pedimented gable ridge 11.0m, three-stage steeple/clock/octagonal belfry/cupola to 20.5m from photos; Overture height 10.2m near ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 209755, sha256 4139fc78a4014af16bdd9c25b74964e0e8a4f94fa4a74c5e6efcdca46f87ffc8.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.20/5** (massing_roof
3.5, openings_bays 3.0, features 3.5,
materials_color 3.5, footprint_fit 2.5).
Largest discrepancy: Three-stage steeple/clock/octagonal belfry/cupola is good, but west entrance pavilion with fluted columns in antis, paneled double door+sidelights, three large stained-glass windows above and full-height paneled corner pilasters are not legible; side 8/8 shuttered + stained-glass rhythm is sparse and rear apse wing is plain. Chosen outline is merged westward, church offset inferred.
Identity: confident-reassigned (detailed Esri footprint score 19.6, 20.4m, main-block+apse plan; named ML blob and tower-only footprint rejected). Footprint problem: chosen outline still merged westward (36.7m long incl. neighbouring massing); church modelled in eastern portion, internal offset inferred.

Stage-5 changes, addressing that discrepancy first: West pavilion made legible: sidelights and paneled double door with centre stile behind the columns in antis, column bases/capitals, entablature and pavilion pilasters; three stained-glass windows above given tracery grids and head trim; full-height corner pilasters on all corners and continuous entablature; side elevations given stained-glass tracery, peaked lintels and shutter louver slats on the 8/8 first-story windows; rear apse wing given corner pilasters, entablature band and stained-glass tracery; clock face with hands, fourth balustrade side, belfry and cupola louver slats.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (541552 bytes, sha256 d1158b738be23f4c6ff67b6e7dfee38d2cbbfe8d3bea8d4c88fa0e6b3e11ef32).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
