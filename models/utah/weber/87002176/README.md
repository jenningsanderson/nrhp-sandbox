---
nrhp_ref: 87002176
name: Upton Apartments
state: utah
county: weber
city: Ogden
address: 2300--2314 Jefferson Ave.
gers_id: bf53a55c-be98-4ebb-9435-bbf8086cf3c1
overture_version: 2
status: held
lon: -111.96454501
lat: 41.22446419
eave_height_m: 11.6
total_height_m: 13.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002176
anchor:
  lon: -111.96454501
  lat: 41.22446419
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002900000042e268d8b9fd5bc097546d37c19c4440b27d6da2bbfd5bc068d0d03fc19c44409a3b9fa6bbfd5bc0c768780ec09c44409a69b1cabbfd5bc05c284f0fc09c44402f2988cbbbfd5bc0b09c73a6bf9c4440c41671f0bbfd5bc0455c4aa7bf9c4440b8f589f2bbfd5bc07bd168bcbe9c4440c4e85eccbbfd5bc0e61192bbbe9c444058a835cdbbfd5bc07b473250be9c4440e11813acbbfd5bc07b473250be9c4440cad644b0bbfd5bc0051d0824bc9c44408843dbd6bbfd5bc09adcde24bc9c44401d03b2d7bbfd5bc059912cbbbb9c4440be1182fabbfd5bc0ed5003bcbb9c4440e7902ffcbbfd5bc077c47cd4ba9c444070010ddbbbfd5bc0e204a6d3ba9c444005c1e3dbbbfd5bc0243ceb64ba9c4440537534b3bbfd5bc08f7c1464ba9c44403b3366b7bbfd5bc03194b833b89c4440417d70e3bbfd5bc0c5538f34b89c4440d53c47e4bbfd5bc019c8b3cbb79c44402969b40bbcfd5bc0ae878accb79c44401d48cd0dbcfd5bc0fc3e77ddb69c4440a09cb2e4bbfd5bc0677fa0dcb69c4440355c89e5bbfd5bc0a9b6e56db69c4440ed5003bcbbfd5bc014f70e6db69c4440ac8f87bebbfd5bc0034a9e46b59c4440595249f8b9fd5bc0c78d113fb59c4440657330f6b9fd5bc09d7ef55db69c44409ba0979bb9fd5bc073ff475cb69c44407d42d197b9fd5bc0dd955d30b89c4440d6b848ebb9fd5bc072553431b89c4440249babe6b9fd5bc0dc476e4dba9c4440d7451b91b9fd5bc0b3c8c04bba9c44408347c08db9fd5bc0a0e1cd1abc9c4440e8de1edfb9fd5bc0c9607b1cbc9c44400021eddab9fd5bc0c8128c39be9c44408f68a78bb9fd5bc09f93de37be9c4440710ae187b9fd5bc0f7ec1406c09c44400021eddab9fd5bc0216cc207c09c444042e268d8b9fd5bc097546d37c19c4440
  bbox:
  - -111.96461486816406
  - 41.22427749633789
  - -111.96444702148438
  - 41.224647521972656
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

# 87002176 — Upton Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1925 Upton: large 3.5-story eclectic/Period Revival multi-color brick, rectangular broad side to Jefferson, three evenly spaced projecting vestibule/stairways, geometric light/dark brick panels, ceramic tile + cast stone columns/entablatures at entrances, paned casements, Roman-arched French doors in stairwells over entries, garages behind (not modelled). Photo p.1: west broad facade, three entries, diamond panels.

## Match decision

Nearest 4.9 m score 35.1 margin 10.8, 423 m2/14x41 m broad-side 3 floors; accepted.
Anchor = footprint ring vertex-mean (-111.96454501, 41.22446419),
never the NRHP point [-111.96464311099999, 41.22431142900007]. Footprint 426 m2,
Overture version 2, sources ['Esri Community Maps'], name None,
height None, floors 3. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.6 m, total 13.1 m. 3 stories + raised basement eave 11.6, cornice 12.15, chimney 13.1; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

three west vestibules deepened with cast-stone columns/entablatures, doors/steps, Roman-arched French doors; stepped diamond brick panels on west face; duplicate west rows removed. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002176 Upton Apartments (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Geometric light/dark brick diamond panels and three vestibule entries weak
footprintProblem: none
Fix instructions: Add diamond brick panels, project three vestibules, ceramic/cast-stone entry trim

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
Largest discrepancy: Rear/side elevations sparse (few small windows) and diamond brick panels barely read
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Broad 3.5-story massing, three projecting vestibules with arched stair windows, entry trim and small diamond accents now present on front. Wall texture 0.69/0.50/0.39 multi-color brick approximated. Regression: vestibules/diamonds added (2200->3412 tris), front rhythm regular; sparse rear keeps openings below bar.
