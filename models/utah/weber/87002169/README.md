---
nrhp_ref: 87002169
name: Helms Apartments
state: utah
county: weber
city: Ogden
address: 2248--2250 Jefferson Ave.
gers_id: 6a556f07-1117-4524-b246-cbdb59dde7f2
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96439688
lat: 41.22590044
eave_height_m: 8.8
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002169
anchor:
  lon: -111.96439688
  lat: 41.22590044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004edb7525b8fd5bc00a34338eec9c44405a0d2ec2b9fd5bc0572d9f9bec9c444048e757ceb9fd5bc0eecad35ee99c4440f4442113bafd5bc0ac095861e99c444071c22918bafd5bc077b4160be89c4440a8ca5246b7fd5bc09b00c3f2e79c444019106b3bb7fd5bc046c8e5e4ea9c4440e99f3b1cb8fd5bc0828472ecea9c44407e5f121db8fd5bc094652daaea9c4440c037972cb8fd5bc0292504abea9c44404edb7525b8fd5bc00a34338eec9c4440
  bbox:
  - -111.96448516845703
  - 41.22582244873047
  - -111.96429443359375
  - 41.22597122192383
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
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

# 87002169 — Helms Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1919 Helms: 2.5-story brick, smallest/most interesting, French-doored central entrance with sidelights under bracketed hip-roof canopy, three tall thin Roman-arched windows above (72 panes, brick keystones), Chicago windows flat arches, 3-color brick, deep overhanging wood cornice on paired large brackets, undulating geometric parapet, ornamental attic vents, garages behind (not modelled). Photo p.1: west facade, triple arched windows, canopy, brackets.

## Match decision

Nearest 7 m score 33 (<34 assumptive), 181 m2/16x17 m centroid latitude matching 2248-50; ML height 2.11 rejected vs documented 2.5 stories; identity_held.
Anchor = footprint ring vertex-mean (-111.96439688, 41.22590044),
never the NRHP point [-111.96454629899995, 41.22584357800008]. Footprint 182 m2,
Overture version 3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 2.11088228225708, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.8 m, total 10.3 m. 3 stories + raised basement eave 8.8, cornice 9.350000000000001, chimney 10.3; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

hip-roof entry canopy with brackets, sidelights and French door; paired cornice brackets, deeper cornice, attic-vent discs, undulating parapet, raised-basement windows; overlapping triple-arch/front rows and duplicate west rows removed. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002169 Helms Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Triple Roman-arched windows present but bracketed deep cornice and hip-roof entrance canopy absent; floor count compressed
footprintProblem: unsure-match
Fix instructions: Add paired brackets, hip canopy with sidelights, attic vents, undulating parapet detail
Identity-held: score 33 assumptive; stays HELD.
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

Re-judge scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven; front upper Chicago windows missing and floor count compressed vs 2.5 stories
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Triple Roman-arched windows, hip-roof entrance canopy with sidelights, parapet brackets/vents now present, but front reads 1.5 floors over basement and bracket blocks sit oddly on parapet. Wall texture 0.69/0.50/0.39 brick plausible, 3-color work absent. Regression: canopy/brackets added (1108->1510 tris); parapet block placement is a minor detail regression; identity-held stays HELD.
