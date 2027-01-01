---
nrhp_ref: 87002161
name: Fairview Apartments
state: utah
county: weber
city: Ogden
address: 579--587 Twenty-seventh St.
gers_id: 0455c82c-086d-4202-9ce6-99db205d14a0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.97746376
lat: 41.21626336
eave_height_m: 11.8
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002161
anchor:
  lon: -111.97746376
  lat: 41.21626336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000005d8940f58ffe5bc0fe220d13b29b44407bfe0f0b90fe5bc06ee3aa0da99b4440e245bafa8cfe5bc0afa4260ba99b4440c4d0eae48cfe5bc004560e2db29b44409329d5f48ffe5bc0a54dd53db29b44405d8940f58ffe5bc0fe220d13b29b4440
  bbox:
  - -111.97755432128906
  - 41.216094970703125
  - -111.97734832763672
  - 41.21637725830078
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
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002161 — Fairview Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1916 Fairview, identical to Browning except hillside: 3-story Prairie brick flat roof, horizontal block broad facade, two vestibule entrances, C-shaped rear with frame porches between end wings, projecting front porch wings, wide cornice, leaded glass, two brick colors, flat-arched casements in 3s/4s, 9-car garage behind (not modelled). Photo p.1: broad facade four shafts like Browning.

## Match decision

Tiny 8-9 m2 traces at point rejected as sheds; reassigned to 484 m2/17x31 m trace 10 m north, area/dims converging with identical-to-Browning plan (413 m2/18x32) rotated, lon matching point; identity_held.
Anchor = footprint ring vertex-mean (-111.97746376, 41.21626336),
never the NRHP point [-111.97752391099999, 41.21600586100004]. Footprint 487 m2,
Overture version 2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None,
height 4.3198981285095215, floors 1. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.8 m, total 13.3 m. 3 stories + raised basement eave 11.8, cornice 12.350000000000001, chimney 13.3; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

four east shafts projected full scale with piers, leaded windows, spandrels; wide cornice; two vestibule doors/steps; C-shaped rear end wings with frame porches/rails/columns; duplicate east rows removed. Reassigned trace still unproven. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002161 Fairview Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Shafts/windows sparse vs identical-to-Browning broad facade; C-shaped rear not expressed
footprintProblem: unsure-match
Fix instructions: Project four shafts, denser 3/4-ganged casements, C-shaped rear wings; prove reassigned trace
Identity-held: reassigned trace; stays HELD.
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

Re-judge scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Reassigned trace identity unproven; leaded glass/two-color brick simplified
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Broad Prairie facade with four shafts, dense 3/4-ganged casements and C-shaped rear with porch wings now matches Browning-identical description. Wall texture 0.60/0.35/0.28 brick plausible. Regression: shafts/rear porches added (2064->4064 tris), openings regular; identity-held stays HELD despite geometry near bar.
