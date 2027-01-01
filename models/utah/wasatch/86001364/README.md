---
nrhp_ref: 86001364
name: Watkins, John and Margaret, House
state: utah
county: wasatch
city: Midway
address: 22 W. Hundred S
gers_id: 709ed2c1-f829-4141-bf74-dba10b358b53
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.47296493333333
lat: 40.510728050000004
eave_height_m: 3.5
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001364
anchor:
  lon: -111.47296493333333
  lat: 40.510728050000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006b92697e46de5bc0d6b03acd5d414440662321db43de5bc041f163cc5d414440662321db43de5bc01c29b6dd5f414440e9e797d244de5bc08869dfdc5f414440e9e797d244de5bc0f81e89f2604144406b92697e46de5bc0635fb2f1604144406b92697e46de5bc0d6b03acd5d414440
  bbox:
  - -111.4730526
  - 40.510675
  - -111.4728916
  - 40.5107711
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001364 — Watkins, John and Margaret, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1867 John and Margaret Watkins House: one-story three-room house, gable roof, stuccoed masonry walls, three one-room apartments for three wives, indented front porch centered on facade with separate exterior front door per apartment, rear doors per apartment, three massive chimneys on ridge over large open fireplaces. Photos p.1 viewed (southeast corner, three chimneys). Section 7 read.

## Match decision

Top candidate score 33.9 (<34), margin 19.2, 126 m2, 6.1 m; <=25 m rule size convergence. Identity held (score just below bar).
Anchor = footprint ring vertex-mean (-111.47296493333333, 40.510728050000004),
never the NRHP point [-111.47310732699998, 40.51066784300008]. Footprint 126.4 m2,
dist 6.1 m, score 33.9, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.5 m, total 5.9 m. Eave 3.5/ridge 5.9 m one-story gable; Overture height 3.33 m corroborates eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Widened indented porch into a centred recessed bay serving all three doors (cheek walls, entablature, four posts, wide steps/deck), enlarged ridge chimneys to massive scale with caps. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 86001364 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Three doors, three ridge chimneys and stucco mass read well, but indented porch covers only centre door instead of centred recess serving the three apartments.
footprintProblem: unsure-match

Fix instructions: Recess full porch bay into facade with separate doors opening to it, massive chimney scale, confirm just-below-bar trace.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Three doors, centred recessed porch and three massive ridge chimneys read vs photo; stucco detail plain.
footprintProblem: unsure-match
Regression check: Windows/doors regular; no floating features; silhouette correct, chimneys slightly oversize.
Justification: Stucco palette correct; score just below bar, identity unproven in cache, HELD despite 3.40.
