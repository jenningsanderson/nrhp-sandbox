---
nrhp_ref: 87002156
name: Arvondor Apartments
state: utah
county: weber
city: Odgen
address: 823 Twenty-third St.
gers_id: dca72361-6d89-4eb8-9b82-74214415ed1d
overture_version: 3
status: held
lon: -111.95824796
lat: 41.2243827
eave_height_m: 10.6
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002156
anchor:
  lon: -111.95824796
  lat: 41.2243827
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c481ebe552fd5bc0460c9645bc9c4440160445e254fd5bc0ed084c4cbc9c4440876066e954fd5bc0d8aa1386b79c444004824aa654fd5bc043eb3c85b79c444064a18ca754fd5bc03d00f3dab69c4440ffb0a54753fd5bc0c082ead5b69c4440a091634653fd5bc031dc6fa3b79c44406a7ea1ec52fd5bc09c1c99a2b79c4440c481ebe552fd5bc0460c9645bc9c4440
  bbox:
  - -111.95832061767578
  - 41.22432327270508
  - -111.95818328857422
  - 41.22450256347656
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 87002156 — Arvondor Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1925 Arvondor: 3-story brick flat roof, narrow side to street (23rd), square facade, deep bracketed overhanging cornice, cantilevered front balconies, flat-arched Chicago windows, shallow pilasters, stucco side/rear, 6 units, 6-bay garage behind (not modelled). Photo p.1: north facade balconies + deep cornice, stucco side.

## Match decision

Point-in-footprint score 90, 178 m2/12x20 m narrow-end plan; accepted.
Anchor = footprint ring vertex-mean (-111.95824796, 41.2243827),
never the NRHP point [-111.95820267699997, 41.22445516000005]. Footprint 180 m2,
Overture version 3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 5.356253623962402, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.6 m, total 12.1 m. 3 stories + raised basement eave 10.6, cornice 11.15, chimney 12.1; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

duplicate north rows removed so Chicago windows read separately; pilasters between bays, window mullions, balcony side rails and support brackets, deeper cornice with full-scale brackets. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002156 Arvondor Apartments (UT-16, independent judge)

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
Largest discrepancy: Front balcony windows merge into black bands; bracketed deep cornice not expressed
footprintProblem: none
Fix instructions: Separate Chicago windows with mullions/piers, add balcony rails and cornice brackets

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

Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Front Chicago windows sparse (one bay/floor vs photo pairs flanking balconies); rear windows merge into black bands
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Narrow-end 3-story massing, cantilevered balconies with rails, bracketed deep cornice and side window grid now expressed. Wall texture 0.60/0.35/0.28 brick correct. Regression: balconies/brackets added (1640->1976 tris); rear merged bands are geometry/painter-dark accent, front regularity retained, but openings keep it below bar.
