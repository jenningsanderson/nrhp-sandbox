---
nrhp_ref: 87002158
name: Avon Apartments
state: utah
county: weber
city: Ogden
address: 961 Twenty-fifth St.
gers_id: 9ebf7531-ddac-49cc-8045-13d2eafb3f6e
overture_version: 3
status: held
lon: -111.95467299
lat: 41.22019906
eave_height_m: 10.4
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002158
anchor:
  lon: -111.95467299
  lat: 41.22019906
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000290000000adc15551afd5bc08104c58f319c4440813d26521afd5bc0b773ab31329c4440f89b9a151bfd5bc0f22f3839329c4440813a8a181bfd5bc06ac2f693319c444039155fa31bfd5bc028017b96319c4440d43549e21bfd5bc052802898319c4440c81462e41bfd5bc0ff6d60bc309c44402df477a51bfd5bc06aae89bb309c444069b004ad1bfd5bc04e452a8c2d9c444016116a2b1bfd5bc0fb46cf882d9c444051cdf6321bfd5bc00d8ae6012c9c4440db6e826f1afd5bc03d0e83f92b9c44409fb2f5671afd5bc012899d842d9c44409335ea211afd5bc0e909f0822d9c444010b3f2261afd5bc0138fd5f72b9c44401dd7755e19fd5bc00152f6f12b9c44406ab9d85919fd5bc0014cbe7e2d9c44400539831a19fd5bc06c8ce77d2d9c444035d4282419fd5bc0d2cd59fa2b9c4440ac38d55a18fd5bc0ae539bee2b9c4440b23dc45018fd5bc084ceb5792d9c4440419c871318fd5bc05a4f08782d9c4440e8983d1a18fd5bc00152f6f12b9c44404dd7135d17fd5bc0c69569ea2b9c4440a7da5d5617fd5bc07291d6732d9c4440a1a75c3c17fd5bc07291d6732d9c44409b8b643417fd5bc04662ddd3309c4440e83fb50b17fd5bc01de32fd2309c4440d602d60517fd5bc0ecfc361f329c4440e884d04117fd5bc0ab3bbb21329c4440b8e68efe17fd5bc0e6f74729329c444041857e0118fd5bc0c9ca2f83319c4440e2aa573618fd5bc05e8a0684319c4440faec253218fd5bc0a536cc2b329c4440828879fb18fd5bc0c9b08a37329c444035a6160019fd5bc046483888319c4440b27f434d19fd5bc070c7e589319c4440bda02a4b19fd5bc06375502e329c4440b17ca7131afd5bc075b22f34329c4440dbfb54151afd5bc05885178e319c44400adc15551afd5bc08104c58f319c4440
  bbox:
  - -111.95484161376953
  - 41.220088958740234
  - -111.95452880859375
  - 41.22028350830078
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 87002158 — Avon Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1908 Avon, remodeled 1915: 3-story rusticated sandstone facade Romanesque/Prairie, flat roof, four projecting vestibule/stairway entrances, segmental-arched leaded windows main level, flat-arched fancy windows, four Prairie porches with stucco columns/fancy capitals + wide cantilevered flat eaves, sunken plaza stairs to subterranean level, stucco sides/back, rear frame porches, duplex+garages contributing (not modelled). Photo p.1: north front, four porch towers, exterior stairs.

## Match decision

Point-in-footprint score 90, 433 m2/26x22 m; accepted.
Anchor = footprint ring vertex-mean (-111.95467299, 41.22019906),
never the NRHP point [-111.95480097999996, 41.22024964900004]. Footprint 437 m2,
Overture version 3, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None,
height 3.8989510536193848, floors 2. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.4 m, total 11.9 m. 3 stories + raised basement eave 10.4, cornice 10.950000000000001, chimney 11.9; flat roof flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

four north Prairie porch towers deepened, stucco columns with capitals, cantilevered eaves at three levels, doors, sunken-plaza stairs/rails, leaded tower windows; duplicate north rows removed. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 87002158 Avon Apartments (UT-16, independent judge)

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
Largest discrepancy: Four Prairie porch towers flattened; exterior stairs/columns underscaled vs photo
footprintProblem: none
Fix instructions: Project four vestibule/porch towers with stucco columns, cantilevered eaves and sunken-plaza stairs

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

Re-judge scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Four Prairie porch towers still flattened into facade; stucco columns/cantilevered eaves/sunken-plaza stairs under-scaled
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Four vestibule bays with segmental-arched leaded windows, doors and steps now read on front (az135) and side/rear grids are regular, but projecting towers/columns that define the photo remain applied detail. Wall texture 0.65/0.60/0.52 rusticated stone plausible. Regression: arches/vestibules added (2812->4380 tris), no irregular openings.
