---
nrhp_ref: 86003659
name: Dalton, John L. and Elizabeth, House
state: utah
county: weber
city: Ogden
address: 2622 Madison Ave.
gers_id: 7e60ad7b-e278-4ca1-8bc4-47f58152f396
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.9618892
lat: 41.21817439
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003659.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003659.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003659
anchor:
  lon: -111.9618892
  lat: 41.21817439
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000d976da1a91fd5bc03f2d509ced9b44401bdc31d090fd5bc0d4ec269ded9b4440039a63d490fd5bc04d011f72e99b44406a3a96d28efd5bc0d083166de99b4440755b7dd08efd5bc0ca22032fe99b4440b792c2618efd5bc0a1a3552de99b444082f22d628efd5bc00b9cc7bce99b4440a583f57f8efd5bc0e21c1abbe99b44402806ed7a8efd5bc02e6c729deb9b44409374289e8efd5bc02e6c729deb9b44400ad6389b8efd5bc002db1c42f09b44406f568eda8efd5bc0d85b6f40f09b4440b1170ad88efd5bc097804ef7f09b4440ece4677e90fd5bc014fe56fcf09b444080a43e7f90fd5bc03892ba53f09b4440cee2c5c290fd5bc061116855f09b44402d0208c490fd5bc05c6ed51aef9b4440b0f72c1991fd5bc0f12dac1bef9b4440d976da1a91fd5bc03f2d509ced9b4440
  bbox:
  - -111.96198272705078
  - 41.21805191040039
  - -111.9618148803711
  - 41.218292236328125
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

# 86003659 — Dalton, John L. and Elizabeth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1886 Dalton House, Second Empire: 2-story brick, projecting central pavilion, highly decorative wall dormers, bell-cast mansard roof (half-round cedar lower rake, flat-seamed tin upper), 1-story brick rear wing with parapet + minimally raked flat roof flanked by shallow covered porches, painted soft red brick, 2/2 sashes, decorative cornice. Photo p.1: west front, full-width porch, two mansard dormers, central pavilion.

## Match decision

Nearest 16.3 m score 23.7 (<34, assumptive), 294 m2/14x27 m 2 floors h6.78 converging with 2-story mansard house + rear wing; next candidate 127 m2 too small; identity_held.
Anchor = footprint ring vertex-mean (-111.9618892, 41.21817439),
never the NRHP point [-111.96204435399994, 41.217937523000046]. Footprint 296 m2,
Overture version 2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None,
height 6.776220321655273, floors 2. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.6 m. Eave 6.4, mansard top 9.6, chimneys to 10.4; Overture h 6.78.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

central pavilion projected with door and 2/2 sashes, denser front sash bays, six porch columns, porch rails/steps, cornice brackets, dormer caps. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 86003659 Dalton, John L. and Elizabeth, House (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Front openings sparse (two upper windows) and central pavilion/full-width porch columns weak vs photo
footprintProblem: unsure-match
Fix instructions: Add documented 2/2 sash bays, pavilion projection, porch columns; keep mansard dormers
Identity-held: score 23.7 assumptive; stays HELD.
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
Largest discrepancy: Central pavilion projection weak and rear/rear-wing elevations largely blank; identity unproven
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Bell-cast mansard, wall dormers, full-width porch columns and denser 2/2 sash bays now match photo front (az225); side windows present but rear wing is a blank box. Wall texture 0.60/0.35/0.28 red brick plausible. Regression: porch/dormers/windows added (1058->1982 tris), no massing removed; identity-held stays HELD.
