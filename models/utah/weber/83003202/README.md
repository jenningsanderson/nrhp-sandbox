---
nrhp_ref: 83003202
name: Ogden/Weber Municipal Building
state: utah
county: weber
city: Ogden
address: 2541 Washington Blvd.
gers_id: eb211366-1aad-400a-adfa-a8f5c8fd4260
overture_version: 4
status: finished
lon: -111.97118345
lat: 41.21958889
eave_height_m: 50
total_height_m: 56
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003202.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003202.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003202
anchor:
  lon: -111.97118345
  lat: 41.21958889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000a3df635529fe5bc030c7e182229c444067203b142afe5bc083c53c86229c4440389c9e1c2afe5bc00f03a7881d9c44407f03498e2afe5bc03882548a1d9c44402600ff942afe5bc005c3b986199c4440a9f8bf232afe5bc0db430c85199c44407974232c2afe5bc0ae47e17a149c44406851e97129fe5bc0f0085d78149c4440fd10c07229fe5bc079341f21149c444028caef7e26fe5bc0ea793716149c44405d6a847e26fe5bc0490ca771149c44409352d0ed25fe5bc01f8df96f149c44408d36d8e525fe5bc04c89247a199c4440707ced9925fe5bc0b7c94d79199c44401c7e929625fe5bc0f83cda931b9c4440c97f379325fe5bc02c4a647a1d9c44401cdab6de25fe5bc0c1093b7b1d9c444016bebed625fe5bc036ccd078229c4440f817416326fe5bc05f4b7e7a229c44402eb8d56226fe5bc09b632fca229c4440d97ff85429fe5bc02a1e17d5229c4440a3df635529fe5bc030c7e182229c4440
  bbox:
  - -111.97135162353516
  - 41.219356536865234
  - -111.97103118896484
  - 41.21981430053711
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 83003202 — Ogden/Weber Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1939 Art Deco municipal building, 12 stories, warm brick + glazed terra cotta trim; symmetrical rectangular base, side wings step down from taller central mass; metal casements separated by brick pilasters; flat roofs with terra cotta coping; main entrance centered on east facade in projecting flat-roofed pavilion, stairs, four doors with geometric transoms. Photo p.1: stepped tower over 3-story base wings.

## Match decision

Named candidate 'Ogden/Weber Municipal Building', point-in-footprint, score 115, 1112 m2, 12 floors/56 m; accepted, margin >100.
Anchor = footprint ring vertex-mean (-111.97118345, 41.21958889),
never the NRHP point [-111.97113623899997, 41.21966295000004]. Footprint 1120 m2,
Overture version 4, sources ['OpenStreetMap'], name Ogden/Weber Municipal Building,
height 56.0, floors 12. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 50 m, total 56 m. Overture h=56 m/12 floors; base 11.5, tower eave 50, crown 54, pole to 56.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

two stepped shoulder volumes (26 m and 38 m) with window bands on all faces, terra-cotta coping and pilasters; east entrance pavilion enlarged with four doors, transoms and wide stairs. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 83003202 Ogden/Weber Municipal Building (UT-16, independent judge)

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
Largest discrepancy: Missing intermediate stepped shoulder massing between 3-story base wings and tower; tower reads as one slab and entrance pavilion is undersized vs photo
footprintProblem: none
Fix instructions: Add stepped mid-height shoulder volumes, terra-cotta coping/pilaster emphasis, enlarge east entrance pavilion/stairs; keep named footprint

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

Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Side/base elevations still plainer than photo and terra-cotta coping reads as dark flat roof caps; entrance pavilion remains small
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Stepped shoulder tiers now step base-to-tower as in photo/Section 7 (12-story, east pavilion, pilastered casements); windows regular at az0/45/135/225/315. Wall texture mean 0.73/0.61/0.46 warm brick, cream trim, dark roof; cream walls/dark caps in flat renders are painter artifacts (texture ignored), bowtie window triangulation is not geometry. Regression: stage3 slab tower -> stage5 stepped massing, tris 8768->14652, no openings lost or irregularised.
