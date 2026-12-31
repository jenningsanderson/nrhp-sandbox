---
nrhp_ref: 87002168
name: Geffas Apartments
state: utah
county: weber
city: Ogden
address: 2675 Grant Ave.
gers_id: b04d30c0-e11b-48e7-b6db-0eafa18a62d6
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.97382947
lat: 41.21693748
eave_height_m: 11.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002168
anchor:
  lon: -111.97382947
  lat: 41.21693748
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008484285f50fe5bc0257fe662c29b4440dd87725850fe5bc07d1464bac69b444088abb99253fe5bc00bcf4bc5c69b4440bd4b4e9253fe5bc0be310400c79b444011ebe81354fe5bc0e8b0b101c79b444005ca011654fe5bc09b19a2afc59b444082a6ca9c53fe5bc0719af4adc59b4440d5a425a053fe5bc04969368fc39b44401607e11b54fe5bc007a8ba91c39b44400be6f91d54fe5bc09191fd3dc29b4440a609809653fe5bc0d252793bc29b4440dba9149653fe5bc0b439ce6dc29b44408484285f50fe5bc0257fe662c29b4440
  bbox:
  - -111.97388458251953
  - 41.216861724853516
  - -111.97364044189453
  - 41.21701431274414
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002168 — Geffas Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1922 Geffas: 3-story brick flat roof, three colors striated brick, cast concrete trim, projecting 1-story entry vestibule, square front with vertical feeling from six brick pilasters, flat-arched casements ganged 2s/3s/4s, 12 units. Photo p.1: east facade pilasters, entry canopy/vestibule right.

## Match decision

Nearest 9 m score 31 (<34 assumptive), 266 m2/19x16 m h6.46 converging square-front 3-story form; identity_held.
Anchor = footprint ring vertex-mean (-111.97382947, 41.21693748),
never the NRHP point [-111.97395897699994, 41.21693679300006]. Footprint 268 m2,
Overture version 3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 6.459430694580078, floors None. Duplicate-GERS check:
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

projecting 1-story east entry vestibule volume with roof, door, side windows and steps; six pilasters deepened with cast capitals/bases; ganged-casement sill/lintel bands and striated-brick bands; duplicate east rows removed. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002168 Geffas Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Projecting 1-story entry vestibule reduced to a canopy; six-pilaster vertical rhythm weak
footprintProblem: unsure-match
Fix instructions: Build entry vestibule volume, strengthen pilasters and ganged casements
Identity-held: score 31 assumptive; stays HELD.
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

Re-judge scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven; three-color striated brick and cast-concrete trim simplified
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Projecting 1-story entry vestibule volume, six-pilaster front rhythm and ganged casements now expressed; side/rear grids regular. Wall texture 0.60/0.35/0.28 brick plausible. Regression: vestibule/pilasters strengthened (1760->2016 tris), no regression; identity-held stays HELD.
