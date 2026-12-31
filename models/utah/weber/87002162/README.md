---
nrhp_ref: 87002162
name: Farnsworth Apartments
state: utah
county: weber
city: Ogden
address: 2539 Jefferson Ave.
gers_id: a1f3051a-fa33-4dac-98c8-854577cb1637
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96524194
lat: 41.21964914
eave_height_m: 11.2
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002162
anchor:
  lon: -111.96524194
  lat: 41.21964914
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b1ab240dc9fd5bc0269b61591f9c4440fea4901ac9fd5bc010adbab31b9c4440a14ca3c9c5fd5bc0cebd2c921b9c4440a14ca3c9c5fd5bc00a4ca7751b9c44408fb39f7bc5fd5bc0758cd0741b9c444054f71274c5fd5bc0ae505a6e1f9c4440fa4fedc2c5fd5bc0d8cf07701f9c4440c4af58c3c5fd5bc0d8a1f54b1f9c4440b1ab240dc9fd5bc0269b61591f9c4440
  bbox:
  - -111.96540069580078
  - 41.219581604003906
  - -111.96516418457031
  - 41.21971130371094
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

# 87002162 — Farnsworth Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1922 Farnsworth: 3-story brick flat roof raised basement, rectangular block square facade, virtually no ornament, center entrance, flat-arched windows cast concrete lintels/sills, projecting deep flat wood cornice, multi-colored striated brick, 16 units. Photo p.1: west facade, large paired windows flanking small center windows, deep cornice.

## Match decision

Tiny traces at shared point rejected; reassigned east-side Jefferson trace 233 m2/20x14 m whose centroid latitude matches 2539 address interpolation between 25th/26th and square-facade 3-story form; identity_held.
Anchor = footprint ring vertex-mean (-111.96524194, 41.21964914),
never the NRHP point [-111.96564789899998, 41.21961892600007]. Footprint 233 m2,
Overture version 2, sources ['Esri Community Maps'], name None,
height None, floors 1. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.2 m, total 12.7 m. 3 stories + raised basement eave 11.2, cornice 11.75, chimney 12.7; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

deep cornice projected with brackets, striated-brick bands, cast lintel/sill bands, centre-entry surround/canopy/steps; duplicate west rows removed. Jefferson Ave identity still unproven. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002162 Farnsworth Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Geometry close (square facade, paired windows, center entry) but identity is reassigned and striated multi-color brick/deep cornice weak
footprintProblem: unsure-match
Fix instructions: Deepen cornice, striated brick variation; prove Jefferson Ave trace identity before any pass
Identity-held: reassigned trace; stays HELD despite near-pass geometry.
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
Largest discrepancy: Jefferson Ave reassigned trace identity unproven; striated multi-color brick not expressed
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Square 3-story facade, paired/wide flat-arched windows, center entry with canopy/steps and banding/cornice now read; side grids regular. Wall texture 0.48/0.29/0.23 dark brick, but striation absent. Regression: entry/banding added (1476->1598 tris), no massing/opening regression; identity-held stays HELD.
