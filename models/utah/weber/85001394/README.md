---
nrhp_ref: 85001394
name: Congregation B'rith Sholem Synagogue
state: utah
county: weber
city: Ogden
address: 2750 Grant
gers_id: d488a3ff-bc7a-4728-ad0b-b3bcb6a54307
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.9730973
lat: 41.2152476
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001394.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001394.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001394
anchor:
  lon: -111.9730973
  lat: 41.2152476
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d7790a6f45fe5bc0f365587b8e9b44401cd544fa48fe5bc07616629a8e9b4440e12fc10449fe5bc0ee2422fc8b9b44409bd4867945fe5bc06b7418dd8b9b4440d7790a6f45fe5bc0f365587b8e9b4440
  bbox:
  - -111.97322082519531
  - 41.21520233154297
  - -111.97298431396484
  - 41.21529006958008
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 4.0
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

# 85001394 — Congregation B'rith Sholem Synagogue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1921 synagogue: single-story brick, gable ends east/west, broad overhang all sides, east wall projecting semicircular apse (ark), north/south walls four bays industrial steel sash 6/6 divided by pilasters, west door flanked by Byzantine columns supporting wide frieze + projecting semicircular pediment with carved Star in tympanum, engraved frieze, ornate Star-of-David grilles over front windows, three steps, recessed doors. Photo p.1: west gable front, arched pediment, columns.

## Match decision

Nearest 13.6 m score 26.4 (<34, assumptive): 160 m2/20x10 m E-W long axis and h=7.31 converge with gable-ends-E/W single-story synagogue vs neighbouring houses h<4.7; identity_held.
Anchor = footprint ring vertex-mean (-111.9730973, 41.2152476),
never the NRHP point [-111.97322063599995, 41.215411680000045]. Footprint 161 m2,
Overture version 2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 7.30507230758667, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m. Eave 4.6, ridge 7.4 (Overture h 7.31); apse cone 6.0.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

roof lowered to shallow gable (ridge 6.15 m, apse cone 5.35 m); Star-grille discs over front windows, bay pilasters strengthened with capitals, wider steps, frieze band. Assumptive match still unproven. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 85001394 Congregation B'rith Sholem Synagogue (UT-16, independent judge)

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
Largest discrepancy: Model roof far steeper than shallow gable in photo; match is assumptive (score 26.4)
footprintProblem: unsure-match
Fix instructions: Lower roof pitch to photo, keep apse/columns/semicircular pediment; prove identity before any pass
Identity-held: assumptive nearest trace; stays HELD.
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

Re-judge scores: 2/3/4/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Oversized full-width semicircular apse and huge roof overhang distort single-story massing; assumptive match unproven
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Front semicircular pediment, Byzantine columns, Star-of-David windows and 4-bay pilastered sides are present, but apse reads as a half-cylinder end and roof is still steep/deep vs shallow gable in photo. Wall texture 0.60/0.35/0.28 brick plausible. Regression: front features added (776->1152 tris) without fixing apse/roof scale; identity-held stays HELD.
