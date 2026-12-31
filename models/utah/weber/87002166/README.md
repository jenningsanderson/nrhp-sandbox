---
nrhp_ref: 87002166
name: Flowers Apartments
state: utah
county: weber
city: Ogden
address: 2681 Madison Ave.
gers_id: d7d8f8b9-7f93-4421-b865-e65da7847323
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96261213
lat: 41.21666128
eave_height_m: 9.4
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002166
anchor:
  lon: -111.96261213
  lat: 41.21666128
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000094f36a2599fd5bc007150b32b89b4440767e9b0f99fd5bc0bdf44075bd9b44403fa484059cfd5bc0eca6ef90bd9b44405d024b099cfd5bc0221c0ea6bc9b44407aa52c439cfd5bc0e15a92a8bc9b4440dac46e449cfd5bc06a865451bc9b4440aae4ad049cfd5bc04007a74fbc9b44402762b6099cfd5bc00c282f8dba9b44404bdc74159cfd5bc037c7b94db89b444094f36a2599fd5bc007150b32b89b4440
  bbox:
  - -111.96267700195312
  - 41.216552734375
  - -111.96246337890625
  - 41.21672439575195
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002166 — Flowers Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1923 Flowers: 2.5-story brick, ten units, wood cornice, concrete sills, flat-arched 1/1 double-hung single/in threes, rectangular broadside to Madison, central corridor, corner lot. Photo p.1: east broad facade, raised basement, deep cornice, entrance right.

## Match decision

Nearest trace rejected by address latitude: 2681 interpolation matches southern 268 m2/18x19 m trace (h5.65) centroid, broadside to Madison; score 28.7 assumptive, identity_held.
Anchor = footprint ring vertex-mean (-111.96261213, 41.21666128),
never the NRHP point [-111.96274287999995, 41.21676067200008]. Footprint 270 m2,
Overture version 2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 5.651937484741211, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.4 m, total 10.9 m. 3 stories + raised basement eave 9.4, cornice 9.950000000000001, chimney 10.9; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

third window row removed - two main floors over raised basement (basement windows + water table added); deep wood cornice with brackets, concrete sill/lintel bands, entrance moved right/south with canopy/columns/steps. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002166 Flowers Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Model shows three window rows for a 2.5-story building (2 floors + raised basement in photo); wood cornice weak
footprintProblem: unsure-match
Fix instructions: Reduce to two main floors over raised basement, deepen cornice, concrete sills
Identity-held: address-interpolation reassignment; stays HELD.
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

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven; entry placement/canopies do not clearly match photo and cornice remains thin
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Floor count corrected to two main floors over raised basement with small basement windows, wide window gangs and bracketed cornice, matching 2.5-story description. Wall texture 0.48/0.29/0.23 dark brick correct. Regression: basement/cornice added (1356->1656 tris), third-row error removed, no new irregularity; identity-held stays HELD.
