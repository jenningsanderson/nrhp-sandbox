---
nrhp_ref: 83004067
name: Piper, Solomon, Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Valley Rd.
gers_id: 51ce87bd-a8c8-4d5a-808a-b06972801302
overture_version: 4
status: held
lon: -72.0007743
lat: 42.8726783
eave_height_m: 2.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004067
sculpt: sculpt.py
anchor:
  lon: -72.0007743
  lat: 42.8726783
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f33ae2900d0052c0f288c047b36f45409a232bbf0c0052c0e01dcf1db36f45400b9755d80c0052c02ea7a90ab26f4540413a86110c0052c0db7a3ce3b16f45400c10bba50b0052c0fcb44071b66f45402f84413e0d0052c0614c9fc2b66f4540f33ae2900d0052c0f288c047b36f4540
  bbox:
  - -72.000828
  - 42.8726162
  - -72.0007109
  - 42.8727649
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-7): Chosen 51ce87bd v4 score24.5 dist15.5m
  area107.9m2 (reassigned from top candidate f53ed21d). Duplicate NRHP point shared
  with 83004065 Rufus Piper: top tall footprint assigned to Rufus 2.5-story front
  block; this elongated 9.6x16.4m footprint fits Solomon... footprint fit 2 (JUDGE,
  mean 3.40 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-7): Chosen 51ce87bd v4 score24.5
    dist15.5m area107.9m2 (reassigned from top candidate f53ed21d). Duplicate NRHP
    point shared with 83004065 Rufus Piper: top tall footprint assigned to Rufus 2.5-story
    front block; this elongated 9.6x16.4m footprint fits Solomon... footprint fit
    2 (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004067 — Piper, Solomon, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

Late-18th-c. clapboard frame Cape farmhouse, 1.5 stories, 5-bay facade, narrow window openings, later 2/2 sash replacing 9/6, smaller replacement central chimney, small 1-story wing (once woodshed) attached to east end. Photo 1 viewed: long low weathered-white Cape, central door, 2 windows each side, small wing right with door/window, dark shingle roof.

## Match decision

Chosen 51ce87bd v4 score24.5 dist15.5m area107.9m2 (reassigned from top candidate f53ed21d). Duplicate NRHP point shared with 83004065 Rufus Piper: top tall footprint assigned to Rufus 2.5-story front block; this elongated 9.6x16.4m footprint fits Solomon 1.5-story Cape-plus-wing. Assumptive identity_held; alternative that 51ce87bd is Rufus ell/barn cannot be eliminated from tranche data alone.
Anchor = footprint ring vertex-mean (-72.0007743, 42.8726783), never the NRHP point [-72.00098767099996, 42.87281672600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands/cornices, porch columns/deck, shutters/steps as documented.

Eave 2.9m/total 5.6m Cape (wing 2.6/4.6m) from 1.5-story form + photo. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: identity unresolved vs Rufus ell/barn): identity cannot be settled in geometry and remains flagged assumptive; honest improvements -- brick central chimney (accent), narrow regular Cape openings, woodshed wing shrunk/lowered subordinate.

## Judge reviews

# Judge review — 83004067 Piper, Solomon, Farm
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity unresolved: this footprint may be Rufus Piper ell/barn rather than Solomon Cape; verify duplicate-point assignment before passing.
footprintProblem: unsure-match
Text/photo: 1.5-story 5-bay Cape, narrow openings, smaller replacement central chimney, small 1-story east woodshed wing. If identity is right, long low massing, 5-bay rhythm, wing and chimney scale fit well; chimney should not be white trim. Fatal uncertainty is assignment: README admits this elongated footprint could be Rufus Piper ell/barn. Footprint fit cannot pass until duplicate-point identity is independently verified.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity unresolved: this elongated footprint may be Rufus Piper ell/barn rather than Solomon Cape; verify duplicate-point assignment before passing.
footprintProblem: unsure-match
Improvement vs prior 3.20: brick central chimney, narrow regular Cape openings and shrunk/lowered woodshed wing fit the nomination if identity is right.
No regression vs stage 3; geometry cannot settle the duplicate-point identity, so footprint fit remains below the pass bar.
