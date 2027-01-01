---
nrhp_ref: 87002172
name: La Frantz Apartments
state: utah
county: weber
city: Ogden
address: 461 Twenty-seventh St.
gers_id: 6fb0eb6e-a740-429a-be56-9fdca4c2e32e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.9686619
lat: 41.21595143
eave_height_m: 10.8
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002172
anchor:
  lon: -111.9686619
  lat: 41.21595143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d621927c00fe5bc0fa57a027af9b4440eebf84c000fe5bc0e15f048d999b44402b2ff99ffcfd5bc01dee7e70999b4440a950dd5cfcfd5bc0a026440aaf9b4440d621927c00fe5bc0fa57a027af9b4440
  bbox:
  - -111.96881103515625
  - 41.215614318847656
  - -111.96851348876953
  - 41.21628952026367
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

# 87002172 — La Frantz Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1919-20 La Frantz: unusually long rectangular 3-story brick flat roof, narrow end to 27th, central corridor 60 units, iron-oxide/painted brick, flat deep wood cornice, raised brick around flat-arched casements, dark brick wainscot, leaded glass front, fancy metal entry canopy. Photo p.1: narrow north facade + long west side, canopy.

## Match decision

Shared erroneous point with Avelan; reassigned to eastern twin 25x75 m long trace (1548 m2, h8.01) by address order 461>449 + 60-unit long plan; identity_held.
Anchor = footprint ring vertex-mean (-111.9686619, 41.21595143),
never the NRHP point [-111.96941313099995, 41.21607428000004]. Footprint 1548 m2,
Overture version 3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 8.01276969909668, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.8 m, total 12.3 m. 3 stories + raised basement eave 10.8, cornice 11.350000000000001, chimney 12.3; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

duplicate 14-window north rows removed; narrow north facade given raised-brick piers, leaded-glass mullions, dark wainscot, fancy hip metal canopy, door/steps, cornice brackets. Twin identity (461>449) still unproven. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002172 La Frantz Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/3/2/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Long narrow-end massing correct but narrow facade/canopy/leaded glass not expressed; twin identity rests only on address order 461>449 (eastern trace, lon -111.9686619)
footprintProblem: unsure-match
Fix instructions: Express narrow-end facade/canopy/wainscot; prove twin assignment with address/parcel evidence before any pass
Identity-held: apartment-twin reassignment critically checked - address order plausible but not proof, near-identical to Avelan; stays HELD.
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
Largest discrepancy: Twin identity rests only on address order (461 eastern trace), unproven; rear windows merge into bands
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Unusually long narrow-end massing correct, entrance canopy, dark wainscot and regular side casements now present, mirroring Avelan as documented. Wall texture 0.69/0.50/0.39 brick plausible. Regression: canopy/wainscot added (4172->4678 tris), no regression; identity-held stays HELD.
