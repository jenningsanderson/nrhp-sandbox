---
nrhp_ref: 87002170
name: Hillcrest Apartments
state: utah
county: weber
city: Ogden
address: 2485 Monroe Ave.
gers_id: f99da076-4071-4a53-bfff-ba7da2a519a0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.95955529
lat: 41.22073022
eave_height_m: 11.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002170
anchor:
  lon: -111.95955529
  lat: 41.22073022
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000042ccca9b68fd5bc0192ab5cd439c44409f0dafda6bfd5bc01f5db6e7439c444028c3a7ef6bfd5bc0b18ba2073e9c4440778368ad68fd5bc0ab58a1ed3d9c4440062747a668fd5bc0f7d50bf43f9c4440831a193f68fd5bc0a4d7b0f03f9c4440a77dce3868fd5bc079aeefc3419c4440b328eca268fd5bc0ccac4ac7419c444042ccca9b68fd5bc0192ab5cd439c4440
  bbox:
  - -111.95972442626953
  - 41.220638275146484
  - -111.95947265625
  - 41.220829010009766
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 87002170 — Hillcrest Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1923 Hillcrest: 3-story brick flat roof, horizontal emphasis, engaged pilasters, tile-capped parapets, two brick colors cast concrete trim, letter R in parapet over entries (not modelled as lettering), wide windows twice as wide as tall fixed/casement, wrought-iron porch/canopy over east entry, storefront sheathed. Photo p.1: long Monroe facade, wide windows, parapet.

## Match decision

Point-in 127 m2 house trace rejected as partial ML split; reassigned to adjacent 345 m2/21x21 m class=apartments h7.84 trace 9 m east at Hillcrest latitude, 3-story form convergence; identity_held.
Anchor = footprint ring vertex-mean (-111.95955529, 41.22073022),
never the NRHP point [-111.95981881599994, 41.22074849900008]. Footprint 345 m2,
Overture version 2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 7.841376304626465, floors None. Duplicate-GERS check:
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

tile parapet caps + pyramid caps over pilasters, engaged pilasters deepened, wrought-iron entry canopy with thin columns/brackets, storefront sign band and sheathed piers; duplicate west rows removed. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002170 Hillcrest Apartments (UT-16, independent judge)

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
Largest discrepancy: Tile-capped parapet, engaged pilasters and sheathed storefront weak despite wide windows
footprintProblem: unsure-match
Fix instructions: Add tile parapet caps, pilasters, wrought-iron entry canopy, storefront band
Identity-held: reassigned from split trace; stays HELD.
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

Re-judge scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven; sheathed storefront and geometric brick motifs/R parapet letter absent
footprintProblem: unsure-match
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Engaged pilasters, wide horizontal windows, tile-capped parapet scallops and entry canopy now read on front; side grids regular. Wall texture 0.48/0.29/0.23 dark brick correct. Regression: pilasters/canopy/parapet added (1760->2012 tris), no opening irregularity; identity-held stays HELD.
