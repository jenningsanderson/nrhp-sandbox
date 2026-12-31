---
nrhp_ref: 87002063
name: Mountain View Auto Court
state: utah
county: weber
city: Ogden
address: 563 W. Twenty-fourth St.
gers_id: f3e790d0-1059-44bc-bf9c-9e2b87cf481d
overture_version: 2
status: held
lon: -111.9915652
lat: 41.22280895
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002063
anchor:
  lon: -111.9915652
  lat: 41.22280895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b99278d473ff5bc04f9b278d879c4440c9c04bba77ff5bc0a9cc83aa879c4440639c1ac377ff5bc040e6b974829c444024eaaae573ff5bc0e7b45d57829c4440b99278d473ff5bc04f9b278d879c4440
  bbox:
  - -111.99169921875
  - 41.222721099853516
  - -111.9914321899414
  - 41.222896575927734
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
---

# 87002063 — Mountain View Auto Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

Mountain View Auto Court, 7-building motel complex 1931-39 around central courtyard: Building C (1926 commercial, 1-story roughly square corner, plastered, clipped 45-degree corner entry, circle motifs, hoods over entrances, storefront windows); four 1-story motel-unit buildings, Mission Revival parapets with alternating gable/half-round motifs over doors/windows, gabled canopy roofs on brackets; 2-story office/house; garage. Photo p.1: Building C corner + courtyard wings behind. Complex: corner building + two courtyard motel wings modelled, remaining units/garage flagged not modelled.

## Match decision

Point-in-footprint score 90, 349 m2 corner building; accepted as matched building of complex, wings added from adjacent traces c4922344/1cb85c80 south (documented courtyard), other buildings not modelled.
Anchor = footprint ring vertex-mean (-111.9915652, 41.22280895),
never the NRHP point [-111.99146315299998, 41.22273294400003]. Footprint 351 m2,
Overture version 2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None,
height 5.5577850341796875, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 5.1 m. 1-story: Building C eave 4.6/parapet 5.1, motel wings 3.9/motifs 4.75; flat roofs flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

Building C clipped 45-degree corner face with door/hood, storefront windows/piers/sign band, circle motifs enlarged; alternating gable/half-round Mission parapet motifs and gabled canopies with brackets on motel wings; remaining buildings added (west wing F, fourth motel wing, 2-story office/house D with tile motif/balcony rail/porthole, garage G) at approximate Section-7 positions - complex extent still held. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002063 Mountain View Auto Court (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 2/2/1/3/3 = 2.20
Verdict: HELD
Largest discrepancy: Complex reduced to blank slabs: Mission Revival parapet gable/half-round motifs, canopies, clipped corner entry and storefronts absent; 4 of 7 buildings missing
footprintProblem: unsure-match
Fix instructions: Model parapet motifs/canopies/clipped corner/storefronts and remaining courtyard buildings or explicitly scope to Building C only
Complex partial model; adjacent-trace wings unproven as a set.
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

Re-judge scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Complex still reads as generic flat-roof slabs; Mission parapet/half-round motifs appear as drum forms on roof planes, canopies/clipped corner weak
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Multiple courtyard volumes and Building C storefronts now modelled (vs blank slabs at stage3), but parapet gable/half-round identity, entrance canopies and clipped 45-degree corner do not read clearly at any azimuth. Wall texture 0.84/0.78/0.67 plaster correct. Regression: volumes/storefronts added (1164->3425 tris) but motif placement is a detail regression; openings regular.
