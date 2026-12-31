---
nrhp_ref: '78000065'
name: St. Mary's Church and Cemetery
state: rhode-island
county: Kent
city: Crompton
address: Church St.
gers_id: 2ec2e451-bcca-4e03-8142-9b0a8925e6b9
overture_version: 4
status: held
lon: -71.51982882105263
lat: 41.68725603157895
eave_height_m: 5.6
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000065
sculpt: sculpt.py
anchor:
  lon: -71.51982882105263
  lat: 41.68725603157895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000006428829348e151c08c71b499f9d74440c963bc9c48e151c0cff6e80df7d7444042d4d8b944e151c04c46dfeef6d74440f5f175be44e151c059b21996f5d744409631f43e44e151c070f4e791f5d744408a100d4144e151c02976340ef5d74440254b9ccb43e151c0d677d90af5d74440316c83c943e151c06beff89bf5d74440c6a1235e43e151c017f19d98f5d74440a8435d5a43e151c02f75eb90f6d744406d173f3242e151c0c939b187f6d74440201ed32442e151c04a969350fad74440d8c7f95143e151c0b0d1cd59fad7444084c99e4e43e151c056e2f038fbd74440788b76cb44e151c0795caf44fbd744402aa913d044e151c08cfbea05fad74440b2101d0247e151c0c2b28817fad74440db8c2eca47e151c0d3ef671dfad74440cf6b47cc47e151c07a34d593f9d744406428829348e151c08c71b499f9d74440
  bbox:
  - -71.5200569
  - 41.6871656
  - -71.5196621
  - 41.6873556
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: 49e82177-ba9c-47ff-b031-b377dcaa5c06
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000065 — St. Mary's Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000065.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1845 wood-framed gable one-storey nave originally 30x50ft, white-painted shingles, fieldstone/granite foundation, four bays each side, flat-headed stained-glass windows; slender brick chimney SW corner (photo 1).
- 1856 chancel east + north/south gabled transepts (cruciform plan); 1859 square 45ft frame tower in front of west entrance with vestibule/choir loft/belfry, Italianate nearly-flat widely overhanging bracketed roof + low balustrade, Gothic pointed portal/windows/louvred belfry.
- Stone retaining wall/steps up from Church St at west front; cross on tower roof in photo 1.

## Match decision

Chosen candidate 0 (2ec2e451) score 44.8, name 'Saint Mary Mission Church', polygon-overlap 1.00, area 409.2m2: cruciform/tower plan west tower + nave + transepts + east chancel/parish block converges; dist 118.8m is to cemetery/district point, not building. Rejected candidate 1 (173.7m2, unnamed, east) as ancillary building.
Chosen GERS 2ec2e451-bcca-4e03-8142-9b0a8925e6b9 (Overture version 4, area 409.2m2).
Anchor = footprint ring vertex-mean (-71.51982882105263, 41.68725603157895), never the NRHP
point (-71.51838296447941, 41.686713343372716). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.6m /
   total 13.7m from documented storeys/form and photos
   (Overture height: 3.0285916328430176).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Stage 5 (fix round, 2026-12-30)

Judge HELD 3.30; largest first: cut the transept rectangle back to the
footprint cruciform notches (main transept v -8.2..10.9 plus narrow south
projection u 3.15..5.52 to v -10) and stepped the east chancel (5.0 m eave)
down from the parish block (4.2 m). Centred transept-end Gothic windows,
added tower side Gothic windows, small chancel Gothic windows, belfry louvre
slats, stone retaining wall at the west front, brick chimney/stained-glass
accent and stone-grey foundation. Regression: height unchanged, plan +1 m
west is the documented retaining wall; Gothic/flat-headed distinction kept.
`rounds/stage-5.gltf` = candidate, verified with `~/.local/bin/uv run python
sculpt.py`; re-rendered `judge-render.png`. Awaiting independent re-judge;
no new score claimed, front matter unchanged.

## Judge reviews

# Judge review — 78000065 St. Mary's Church and Cemetery

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Transept block is a full rectangle (u 0.3..8.0, v -10..11) overfilling cruciform footprint corners, and east chancel/parish block is one undifferentiated mass
footprintProblem: merged

## Per-category justification

- Massing/roof 3.5/5: West square tower (12.4 m + balustrade/cross to 14.15 m, vs documented 45 ft/13.7 m), gabled nave, transepts and east block give cruciform read matching photos 1/3. Deductions: nave width 10.6 m vs documented 30 ft/9.1 m; transept/chancel roofs merge into one large cross-gable mass; tower slightly short before cross.
- Openings/bays 3/5: Nave 4 flat-headed windows/side as documented, tower Gothic portal + 3 tall Gothic windows + belfry opening, east block 2 windows. Deductions: transept Gothic windows misplaced on transept end segments and sparse (1/end); chancel small Gothic windows absent; tower side elevations blank vs photo 1 side Gothic windows.
- Features 3.5/5: Italianate flat overhanging tower roof, balustrade rail, brackets, cross on roof, steps and foundation band all present - identity features strong. Deductions: cross/balustrade coarse; louvred belfry is a plain Gothic opening; stone retaining wall at west front absent; SW brick chimney dark accent, barely reads.
- Materials/color 3.5/5: White shingle wall texture (0.93,0.92,0.88) correct (render beige is texture artefact); dark roof, dark foundation. Deduction: trim cream vs white, chimney near-black not brick.
- Footprint fit 3/5: Tower+nave+east block follow footprint bounds (u -19..13.9, v -10..11) but transept rectangle fills footprint notches at u 0.3..8/v -10..-8.2 and 8..11, and east block fills merged parish/chancel area without step. Partial fit.

## Identity assessment

Identity confident: Overture name 'Saint Mary Mission Church', polygon overlap 1.00, cruciform/tower plan converges; 118.8 m distance is to cemetery/district point. Cemetery not modelled (correct, church only); east parish/chancel merged in footprint flagged.

## Regression/detail check

No regression; openings regular, Gothic pointed forms only where documented (tower/transept), flat-headed nave windows not over-complicated. Cross is a cross, not spire/finial confusion.

## Concrete fix instructions (fix round)

1. Cut transept rectangle back to footprint cruciform notches; step east chancel down from parish block.
2. Add tower side Gothic windows, chancel Gothic windows, louvres in belfry.
3. Add stone retaining wall/steps at west front; brick-colour chimney.

## Re-judge (stage-5, independent, 2026-12-30)

Independent re-judge (did not sculpt stage-5). Evidence: prior JUDGE/README/
sculpt.py, nomination Section 7 + photos in cache-kent-4, `judge-render.png`;
candidate.gltf hash-identical to rounds/stage-5.gltf. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Scores are
massing/openings/features/materials/footprint. Renderer ignores
baseColorTexture (walls beige); materials scored from sculpt.py values.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Nave width 10.6 m vs documented 30 ft/9.1 m and
transept/chancel roofs still merge into one large cross-gable mass
footprintProblem: merged

- Massing/roof 3.5/5: West tower with flat overhanging roof, gabled nave,
  transepts cut back to the cruciform notches with narrow south projection,
  east chancel stepped down from the parish block; cruciform read matches
  photos 1/3.
- Openings/bays 3.5/5: Nave 4 flat-headed windows/side, centred transept-end
  Gothic windows, tower portal/front and side Gothic windows, small chancel
  Gothic windows added. Gothic/flat-headed distinction kept.
- Features 3.5/5: Balustrade, brackets, cross, belfry louvre slats, stone
  retaining wall and steps at the west front. Deductions: cross/balustrade
  coarse, louvres are trim slats over a plain opening.
- Materials/color 3.5/5: White shingle wall (0.93,0.92,0.88), dark roof,
  brick chimney, stone-grey foundation. Trim cream vs white is the deduction.
- Footprint fit 3.5/5: Wall rectangles 97-100% inside the footprint; transept
  notches now respected. East parish/chancel merged footprint remains flagged.
- Regression/detail: Height unchanged; plan +~1 m west is the documented
  retaining wall only. Openings regular, cross is a cross (no spire/finial
  confusion), no over-complication.
