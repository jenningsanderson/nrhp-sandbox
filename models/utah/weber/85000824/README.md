---
nrhp_ref: 85000824
name: Utah School for the Deaf and Blind Boys' Dormitory
state: utah
county: weber
city: Ogden
address: 846 20th St.
gers_id: c3ccdd51-1be9-4b3f-a2f8-102c050ea1a8
overture_version: 1
status: held
lon: -111.95760324
lat: 41.23124852
eave_height_m: 8.6
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000824.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000824.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000824
anchor:
  lon: -111.95760324
  lat: 41.23124852
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000002b700dc74efd5bc0fa658bff969d444043f1193f43fd5bc0c5f6a45d969d444043c3071b43fd5bc08d89833a9b9d44401b5943f34afd5bc022a57e839b9d44402b700dc74efd5bc08d13baa69b9d44402b700dc74efd5bc0fa658bff969d4440
  bbox:
  - -111.95794677734375
  - 41.23114776611328
  - -111.95720672607422
  - 41.23131561279297
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 85000824 — Utah School for the Deaf and Blind Boys' Dormitory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1934-35 Boys' Dormitory, PWA Moderne: 2-story brick, flat roof, long rectangular plan, slightly projecting center block flanked by side wings, large low-relief corner piers defining three sections, horizontal window bands both floors, entrances on side wings recessed with brick pilasters + light-brick geometric tops, dark red brick with two contrasting belt courses (yellow tile squares above 1st floor; white/black dentil-like above 2nd). Photo p.1: long south front, belt courses, corner piers.

## Match decision

Nearest 3.9 m, score 36.1, margin 34.8, 952 m2/62x19 m long block converging with documented plan; accepted.
Anchor = footprint ring vertex-mean (-111.95760324, 41.23124852),
never the NRHP point [-111.95758407799997, 41.231126120000056]. Footprint 959 m2,
Overture version 1, sources ['OpenStreetMap'], name None,
height None, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.1 m. 2 stories + raised basement: eave 8.6, center block 9.1, piers 9.3; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

centre block windowed in horizontal bands south+north with sill/lintel strips; corner/section piers raised with trim caps; yellow-tile square belt and dentil upper belt modelled as individual units; centre coping; entrance geometric tops/steps. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 85000824 Utah School for the Deaf and Blind Boys' Dormitory (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Projecting center block is a large blank panel; horizontal window bands, corner piers and two belt courses barely read
footprintProblem: none
Fix instructions: Window the center block in horizontal bands, raise corner piers, add yellow-tile and dentil belt courses in contrasting trim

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

Re-judge scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Projecting center block and two belt courses (yellow tile / dentil) still barely articulate; basement level absent
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Long 2-story block, horizontal window bands, corner piers and side-wing entrances now read at az135/315, matching PWA Moderne description; center projection and contrasting belt courses remain faint trim lines. Wall texture 0.48/0.29/0.23 dark red brick correct. Regression: bands/piers added stage3->5 (3080->5348 tris), window rhythm regular, no massing lost.
