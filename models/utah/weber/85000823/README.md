---
nrhp_ref: 85000823
name: El Monte Golf Course Clubhouse
state: utah
county: weber
city: Ogden
address: 1300 Valley Dr.
gers_id: 653dbc81-90bd-43f3-b602-a0e684523709
overture_version: 1
status: held
lon: -111.94528224
lat: 41.23371017
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000823.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000823.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000823
anchor:
  lon: -111.94528224
  lat: 41.23371017
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000423745917ffc5bc08d5a0641ec9d44400c21e7fd7ffc5bc0e09ae040ed9d444088c6c9b381fc5bc00a7ceafdeb9d44407ced992581fc5bc0e2a65027ea9d4440d5ed47e581fc5bc0a604696be99d44401de5603681fc5bc0121db8b9e79d4440ad5dc94480fc5bc0069d103ae89d4440ee7d05c47ffc5bc04892d6cee69d4440780b24287efc5bc08ff6e406e89d4440b911bb5b7efc5bc02acf17d6e89d444078c608f27dfc5bc08f667627e99d4440d12577337efc5bc0e2783e03ea9d4440783cd2857dfc5bc0cff3a78dea9d4440844314387efc5bc0817e3a79ec9d4440bfe5fbf37efc5bc06fb72407ec9d4440600bd5287ffc5bc0a5f8f884ec9d4440423745917ffc5bc08d5a0641ec9d4440
  bbox:
  - -111.94544219970703
  - 41.233604431152344
  - -111.94515991210938
  - 41.23380661010742
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
---

# 85000823 — El Monte Golf Course Clubhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1934-35 El Monte clubhouse: picturesque bungalow, rectangular plan, low-pitched gable roof, long side principal elevation, gabled entrance porch slightly off-center, multi-colored random rock facing + stone chimney, exposed purlins/false half-timbering in gables, exposed rafters, porch on massive stone piers, basement exposed at rear. Photo p.1: stone front, shingle gable roof, porch right of center.

## Match decision

Point-in-footprint score 90, 295 m2, margin 90; accepted.
Anchor = footprint ring vertex-mean (-111.94528224, 41.23371017),
never the NRHP point [-111.94533072999997, 41.23365925400003]. Footprint 298 m2,
Overture version 1, sources ['OpenStreetMap'], name None,
height None, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 7.0 m. Eave 4.2, ridge 7.0 from photo vs 24 m length; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

roof lowered to low-pitched gable (ridge 6.1 m, porch 4.35 m), stone chimney and porch piers enlarged, half-timber gable ends, exposed rafter tails, purlin ends, stone porch base/rail/windows. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 85000823 El Monte Golf Course Clubhouse (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Roof too steep/tall for documented low-pitched gable; massive stone porch piers, half-timber gables and stone chimney under-expressed
footprintProblem: none
Fix instructions: Lower roof pitch, enlarge stone chimney/piers, add purlins/rafters and half-timber gable detail

Regression check: candidate = stage-3 (identical triangle count); stage1->2->3 added openings/features without removing massing. Window/bay regularity checked in az45/225 renders - no irregular overlapping openings beyond panelisation. Silhouette details checked against photo/Section 7 (see largest discrepancy).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Rendered rounds/stage-5.gltf
(candidate.gltf identical) at azimuths 0/45/135/225/315 plus stage-3 az45 for
regression, compared with cache-ut16 nomination photo and Section 7 text.
Painter artifacts distinguished from geometry: flat renderer ignores embedded
wall texture (cream walls), dark flat-roof planes dominate elevation projections,
and window quads show bowtie triangulation outlines; materials scored from
glTF palette (wall texture mean, roof/trim/accent factors). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Identity-held stays HELD unless proven.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Roof still tall/steep and dominates walls vs documented low-pitched gable; stone chimney/piers under-scaled
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Long-side windows, gabled entrance porch, exposed purlin/half-timber gable beams added, but roof pitch/massing barely changed from stage3 and massive stone piers/chimney remain small. Wall texture 0.65/0.59/0.52 grey-brown stone plausible; brown roof plane is geometry, cream wall is painter artifact. Regression: beams/porch added (860->1388 tris), openings regular, no regression beyond unchanged roof.
