---
nrhp_ref: '96001323'
name: Red House
state: rhode-island
county: Washington
city: South Kingstown
address: 2403 Post Rd.
gers_id: fdb0e72b-4163-4b18-a5f0-386b0b52281c
overture_version: 2
status: finished
lon: -71.5702622
lat: 41.4007984
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001323
sculpt: sculpt.py
anchor:
  lon: -71.5702622
  lat: 41.4007984
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000000ec92277fe451c0505260014cb34440a1cc50267fe451c06ee1d4624bb344403dc560b47de451c03f5d386b4bb34440cc7f48bf7de451c06c45f69c4fb344408fd48c567fe451c0070abc934fb3444006369d537fe451c0ae96e0794eb34440539f9a8180e451c0079a2a734eb34440aca2e47a80e451c01596d3f94bb3444000ec92277fe451c0505260014cb34440
  bbox:
  - -71.5703434
  - 41.4007381
  - -71.5701724
  - 41.4008671
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: bbba6410-f327-4d28-9498-0ad0f06d0ea7
  judge_agent: d04d2671-5bd4-4207-b18d-ebf1b272e6e4
  fix_agent: c2c7de60-b717-4aa3-ad0f-1354435412fc
  rejudge_agent: d0eae18d-b450-4280-bdd5-ecb1643dbe77
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001323 — Red House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && ~/.local/bin/uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Red House c.1732 Colonial: 2.5-story 4-by-2 bay flank-gable faces south, off-center brick chimney corbelled cap, end-gable kitchen ell 1 bay wide 2 deep 1 story rear north east end, side-gable 1-bay mudroom 1991-92 north end west elevation of ell, wood clapboard (red, name/photo) cornice returns simple trim wood-shingle roof granite-block foundation, ledged door off-center south plain surround splayed lintel granite step, 12/12 sash projecting frames second-floor windows framed into cornice, triple window modern grouping. Photo1 rear/north: steep roof, two chimneys, ell/mudroom foreground.

## Match decision

Chosen fdb0e72b v2 score115 point-in-footprint name-sim 1.00 Red House area161.1m2 L-shape main+rear ell. Identity confident but held per batch publishable false. Neighbour 76e3fa93 west rejected.
Chosen GERS fdb0e72b-4163-4b18-a5f0-386b0b52281c (Overture version 2).
Anchor = footprint ring vertex-mean (-71.57026220, 41.40079842), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.4m/ridge 8.6m 2.5-story steep flank-gable photo; Overture h4.6 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (2026-12-31, judge fixes applied; still held)

Explicit red clapboard wall, white trim/frames, dark glazing, wood-shingle
roof tone, granite-grey foundation base colours; walls panelized, openings
proud. Second-floor heads into cornice, cornice returns, splayed door lintel,
projecting sills, triple-window grouping at east ground facade bay (grouping
documented, exact location inferred), corbelled caps on both brick chimneys,
kitchen-ell vs mudroom volumes/junction sharpened with openings on all faces.
South-facade render.png (rear ell/mudroom behind, not in this view).
Footprint/GERS/anchor unchanged. Held, publishable false, no score.

## Judge reviews

# Judge — 96001323 Red House

Final scores: 4/3/3/2.5/4 = 3.3
Verdict: HELD
Largest discrepancy: The house is recognisable in massing but renders beige instead of red clapboard, with brown bowtie-clipped windows.
footprintProblem: none

## Justification
- Massing (4): Section 7: "2-1/2-story, 4-by-2 bay, flank-gable" house facing south, off-centre brick chimney, 1-story end-gable kitchen ell rear north at east end, side-gable mudroom. Steep flank-gable main block, off-centre chimney, rear ell/mudroom volumes and heights (5.4/8.6 m) match text and photo 1 (rear view, steep roof, two chimneys, ell foreground) well; ell/mudroom junction is a little merged.
- Openings (3): Off-centre ledged door, 12/12 sash with projecting frames, second-floor windows framed into cornice, triple window in modern grouping. Door/steps and two-storey window rhythm are visible, but windows are brown and bowtie-clipped, frames/cornice relationship and triple window are not readable.
- Features (3): Corbelled chimney cap, cornice returns, splayed door lintel, granite step/foundation. Chimney and steps read; cap, returns and lintel are token/absent.
- Materials (2.5): Wood clapboard (red, per name/photo), wood-shingle roof, granite-block foundation. Roof brown-grey is plausible, but walls render beige — red identity lost (no wall base colour in candidate.gltf) and foundation is pale token band.
- Footprint (4): README identity name-exact, point-in-footprint, 161.1 m2 L-shape main+rear ell. Plan converges; footprintProblem none.

## Regression / detail pass
Regular 12/12 sash rhythm is distorted by clipped brown window planes; no over-complication or spire/statue-type error. Silhouette is the strongest of the tranche — failure is material/opening finish, not form.

## Concrete fixes
1. Explicit red clapboard wall colour/texture with white/simple trim, wood-shingle roof tone and granite-grey foundation; verify glTF base colours.
2. Offset window/door planes to fix bowtie clipping; dark glazing, projecting white frames, second-floor heads into cornice, and the documented triple-window grouping.
3. Corbelled chimney caps (both stacks), cornice returns, splayed lintel over ledged door.
4. Sharpen kitchen-ell vs mudroom volumes/roof junction at rear north-east.
5. South-facade render alongside rear view for re-judging.

## Independent re-judge — stage-5
Re-judge scores: 4/4/3.5/4/4 = 3.9
Verdict: PASS
Largest discrepancy: The rear kitchen ell and mudroom are hidden behind the main block in the south-facade render, so their sharpened junction cannot be verified from this view.
footprintProblem: none
Justification: Massing 4 — Section 7's 2.5-story 4-by-2-bay flank-gable house facing south with off-centre brick chimney reads cleanly at 5.4/8.6 m, consistent with photo 1's steep roof and chimneys (rear view); ell/mudroom volumes are behind and only a roof peek is visible. Openings 4 — off-centre ledged door, regular sash with white projecting frames/sills, second-floor heads into the cornice and the triple-window grouping at the east ground bay are all proud with no bowtie clipping, fixing stage-3's brown clipped windows; triple-window exact location is inferred, as README states. Features 3.5 — corbelled chimney cap, splayed door lintel, granite step and cornice returns are present but token at render scale. Materials 4 — explicit glTF base colours verified (red clapboard wall 0.60/0.26/0.20, white trim, wood-shingle roof tone, dark glazing), restoring the Red House identity lost in stage-3 beige, with granite-grey foundation band. Footprint 4 — name-exact, point-in-footprint, 161.1 m2 L-shape main+rear ell unchanged; footprintProblem none. No regression or over-complication; candidate hash-matches rounds/stage-5.gltf.
