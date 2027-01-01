---
nrhp_ref: 94001151
name: Lower 25th Street Historic District (Boundary Increase II)
state: utah
county: weber
city: Ogden
address: 2522 Wall Ave.
gers_id: 9c51316c-0c8d-4295-9528-80be4c54ba38
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.97849335
lat: 41.22012918
eave_height_m: 11.4
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001151
anchor:
  lon: -111.97849335
  lat: 41.22012918
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007d618d0ea3fe5bc0122741c92e9c444095ba641ca3fe5bc02bd1a3f32b9c4440910fd5ef9dfe5bc0a2ed98ba2b9c4440c7af69ef9dfe5bc0675f1ed72b9c4440d9d53fe39dfe5bc0b366bf492e9c44407ab6fde19dfe5bc0894336902e9c44407d618d0ea3fe5bc0122741c92e9c4440
  bbox:
  - -111.97870635986328
  - 41.2200813293457
  - -111.97838592529297
  - 41.220184326171875
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001151 — Lower 25th Street Historic District (Boundary Increase II)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Text PDF not digitized; secondary sources used and inference labelled (see Evidence).

## Evidence

Royal Hotel, 2522 Wall Ave (Lower 25th St Boundary Increase II, 1994; Text PDF not digitized - secondary Ogden Landmarks/Visit Ogden + Photos p.1): 1914 hotel, 3-story brick masonry flat roof, narrow 3-bay west front to Wall Ave, long depth east, storefront ground floor with large display windows/entries, paired sash upper floors, cornice/parapet cap, plainer side walls small windows. Photo p.1 labelled Royal Hotel: west front + south side. Inference labelled: bay counts from photo, materials brick from secondary.

## Match decision

Text undigitized; candidates are split traces of one long building: western 253 m2/27x11 m 3-floor trace at Wall frontage chosen over eastern 2-floor segment, score 29.5/10.5 m assumptive; identity_held.
Anchor = footprint ring vertex-mean (-111.97849335, 41.22012918),
never the NRHP point [-111.97829990199995, 41.22005283900006]. Footprint 255 m2,
Overture version 1, sources ['OpenStreetMap'], name None,
height None, floors 3. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.4 m, total 12.0 m. 3 stories eave 11.4, cornice 11.95; secondary source + photo, inference labelled.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient; secondary for 94001151).

## Stage 5 fix round (UT-16 judge HELD)

eastern split-trace segment modelled as continuation (16.5 m, extent inferred and labelled) with cornice/band continued, small side windows both segments, east-end windows, storefront piers/sign band/brackets. Split-trace extent and undigitized text still held. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 94001151 Lower 25th Street Historic District (Boundary Increase II) / Royal Hotel (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Only western split-trace segment modelled, eastern segment omitted; side windows sparse; nomination text not digitized
footprintProblem: too-small
Fix instructions: Model full long building or prove split-trace extent; add side small windows and cornice cap
Identity-held: split trace, text undigitized; stays HELD.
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

Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Split-trace extent unproven and nomination text not digitized; modelled length exceeds proven western segment
footprintProblem: too-small
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Long 3-story block with storefronts, grouped upper windows, side windows and cornice cap now matches Royal Hotel photo, but identity/extent proof is absent in cache evidence. Wall texture 0.48/0.29/0.23 dark brick plausible. Regression: side windows/storefront added (1116->2356 tris), grids regular; identity-held stays HELD.
