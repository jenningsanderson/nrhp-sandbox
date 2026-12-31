---
nrhp_ref: 87002159
name: Barnhart Apartments
state: utah
county: weber
city: Ogden
address: 336 Twenty-seventh St.
gers_id: 5b0eb001-a4c8-4643-9051-3130b4d9c5d1
overture_version: 2
status: held
lon: -111.97223101
lat: 41.21670812
eave_height_m: 11.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002159
anchor:
  lon: -111.97223101
  lat: 41.21670812
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000003007e68d38fe5bc0a0432ad6ba9b44409026288f38fe5bc00cfa1c69ba9b4440a83d80a037fe5bc08f7c1464ba9b4440137ea99f37fe5bc0a0432ad6ba9b4440b430557a37fe5bc00c8453d5ba9b44408ab1a77837fe5bc041f33977bb9b4440ba7a5fa637fe5bc0d6b21078bb9b444078a2da9637fe5bc061df4e22c29b444072dcce6339fe5bc05bda5f2cc29b4440a77c636339fe5bc0c6489b4fc29b444048a23c9839fe5bc0f0c74851c29b44401202a89839fe5bc0201ed324c29b444059805b1c3afe5bc0de5c5727c29b44409b58e02b3afe5bc00537ad6fbb9b4440479fa05e3afe5bc09af68370bb9b4440a7bee25f3afe5bc0067f64dfba9b444006b0123d3afe5bc0067f64dfba9b44409b6fe93d3afe5bc006f52d73ba9b4440dd05ef5039fe5bc08977256eba9b44404846185039fe5bc089015cdaba9b44403007e68d38fe5bc0a0432ad6ba9b4440
  bbox:
  - -111.9723129272461
  - 41.21662521362305
  - -111.97212219238281
  - 41.21686935424805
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

# 87002159 — Barnhart Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1921-22 Barnhart: 3-story Prairie + raised basement, brick flat roof, narrow side to 27th, two tall porch-like shafts with living-room bays projecting from front, deep flat overhanging metal cornice, triple-ganged casements, vertical facade emphasis, cast concrete lintels/sills, 22 units. Photo p.1: corner, long east side, front shafts left.

## Match decision

Point-in-footprint score 90, 336 m2/16x27 m; accepted.
Anchor = footprint ring vertex-mean (-111.97223101, 41.21670812),
never the NRHP point [-111.97228642299996, 41.216770739000026]. Footprint 338 m2,
Overture version 2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 3.2680978775024414, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.0 m, total 12.5 m. 3 stories + raised basement eave 11.0, cornice 11.55, chimney 12.5; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

two south porch shafts projected full scale with triple-ganged casements, mullions, cast lintels/sills and trim piers; deep metal cornice + brackets; duplicate south rows removed. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002159 Barnhart Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Two tall front porch-like shafts absent; facade is a regular window grid
footprintProblem: none
Fix instructions: Project two front shafts with triple-ganged casements and deep metal cornice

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
Largest discrepancy: Deep metal cornice and raised-basement articulation weak; side elevations are a plain regular grid
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Two tall front porch shafts with triple-ganged casements now project as documented (az315), narrow-end massing correct. Wall texture 0.60/0.35/0.28 brick; painted side/rear brick not differentiated. Regression: shafts added stage3->5 (2112->2648 tris), window rhythm regular, no regression.
