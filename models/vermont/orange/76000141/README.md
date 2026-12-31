---
nrhp_ref: '76000141'
name: Goshen Church
state: vermont
county: Orange
city: Bradford
address: N of Bradford on Goshen Rd.
gers_id: 7f65e422-c4d6-47ba-901f-aab8c8f8a361
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; West front rebuilt
  legibly (twin doors with sidelights/surrounds, windows over doors with muntin grids, louvered gable
  opening) and three 20/20 windows on south/east/north plus triple-tier tower with balustrade/finials
  match photos 1-2. Remaining: drop-arch tympanums/drip moldings render as blank cream discs rather than
  triple drop arches, tower louvers are small slits, and the outline remains offset/merged northward with
  the church in its southern portion.'
lon: -72.1477754875
lat: 44.0478351375
eave_height_m: 5.4
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000141
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; West front rebuilt
    legibly (twin doors with sidelights/surrounds, windows over doors with muntin grids, louvered gable
    opening) and three 20/20 windows on south/east/north plus triple-tier tower with balustrade/finials
    match photos 1-2. Remaining: drop-arch tympanums/drip moldings render as blank cream discs rather
    than triple drop arches, tower louvers are small slits, and the outline remains offset/merged northward
    with the church in its southern portion.'
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: outline offset/merged northward (221m2); church modelled in southern portion of outline,
  offset inferred
sculpt: sculpt.py
anchor:
  lon: -72.1477754875
  lat: 44.0478351375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008878358a760952c09770e82d1e064640d55a9885760952c09770e82d1e06464065d69ccd740952c03868af3e1e064640bf805eb8730952c0c72297491e0646409b65602e730952c0d95f764f1e064640241b5943730952c054e57b4622064640112e2e9f760952c012f6ed2422064640b713db93760952c0a2fec412200646408878358a760952c09770e82d1e064640
  bbox:
  - -72.1478651
  - 44.047796
  - -72.1476551
  - 44.047921
publishable: false
---

# 76000141 — Goshen Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
3.40/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

1834 Goshen Church, 1.5-story clapboard rectangular post-and-beam, pier foundation, metal gable roof (Sec.7). West main: twin paneled doors flanked sidelights, triple drop-arch tympanum over each, 15/15 window centered over each door, louvered opening under gable. Triple-tier tower from ridge at front: square clapboard tier, square flushboard louvered tier, balustrade with tall pyramidal finials on corner posts. Three 20/20 windows south/east/north with drop-arch drip moldings. Photos 1-2 viewed.

## Match decision

named 'Goshen Church', score 58.7, 6.3m. Anchor = footprint ring vertex-mean (-72.1477754875, 44.0478351375), never
the NRHP point (-72.14794322699998, 44.047912033000046).
Footprint problem: outline offset/merged northward (221m2); church modelled in southern portion of outline, offset inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.4m,
   total 14.8m. Eave 5.4m, metal gable ridge 9.0m, triple-tier tower/balustrade/finials to 14.8m from photos; Overture height 9.6m near ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 134207, sha256 908f9c23a4a1d4201db6b1a565360dc885f1bb632c53bfc3fe2eb35069267b23.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.40/5** (massing_roof
3.5, openings_bays 3.5, features 3.5,
materials_color 3.5, footprint_fit 3.0).
Largest discrepancy: Triple-tier tower with balustrade/finials and three 20/20 side windows match, but twin paneled doors with sidelights and triple drop-arch tympanums, 15/15 windows over doors and louvered gable opening are crude/sparse on the west front, and drop-arch drip moldings are missing. Outline offset northward with church in southern portion keeps footprint fit at 3.
Identity: confident (name-sim 1.00 'Goshen Church', score 58.7, 6.3m). Footprint problem: outline offset/merged northward (221m2); church modelled in southern portion of outline, offset inferred.

Stage-5 changes, addressing that discrepancy first: West front rebuilt: sidelights, rectangular surrounds and doorway cornices for the twin paneled doors, triple drop-arch tympanums (large centre arch flanked by two smaller) over each doorway, 15/15 muntin grids and drop-arch drip moldings over the windows over the doors, dark louvered gable opening with slats and drop-arch molding; side and rear 20/20 windows given muntin grids and drop-arch drip moldings; tower louver slats and tier paneling.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (361147 bytes, sha256 e53c2375074f278259d0f2feb04e01e8f701a88ff7307cb2a310f07f9f7189e8).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
