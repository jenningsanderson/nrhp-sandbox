---
nrhp_ref: 90000637
name: Bigelow--Ben Lomond Hotel
state: utah
county: weber
city: Ogden
address: 2510 Washington Blvd.
gers_id: a3eac252-4517-4067-a5ce-784028713f39
overture_version: 4
status: finished
lon: -111.96997065
lat: 41.2203351
eave_height_m: 47
total_height_m: 54
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000637.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000637.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000637
anchor:
  lon: -111.96997065
  lat: 41.2203351
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000093b943d40efe5bc0ea8e6a7d369c4440817c64ce0efe5bc07d70e3bb399c44403e1f0a0b13fe5bc089a8d3cb399c4440ee8623fe17fe5bc0e8de1edf399c444071653f4118fe5bc00626dcd0399c444071aa5a7718fe5bc0adc66d8f399c4440881a3b9718fe5bc0d7e9f648399c444017d522a218fe5bc036960bf0389c44401df11aaa18fe5bc0cd678a4a349c4440f98d65b018fe5bc088c73489309c4440549a835616fe5bc0238cfa7f309c4440b3b9c55716fe5bc0caa255d22f9c4440cb8b023315fe5bc04d254dcd2f9c44406c6cc03115fe5bc0be50c076309c44409131d2e613fe5bc041d3b771309c4440679eb70c13fe5bc0edd45c6e309c4440fd6662ba10fe5bc088992265309c444028bb99d10ffe5bc0a0dbf060309c44405d5b2ed10ffe5bc0cfe9c3c4309c444069f2de620ffe5bc0a66a16c3309c4440abb35a600ffe5bc07be5304e329c4440041665db0efe5bc05166834c329c444093b943d40efe5bc0ea8e6a7d369c4440
  bbox:
  - -111.97026062011719
  - 41.22020721435547
  - -111.96965026855469
  - 41.220516204833984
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

# 90000637 — Bigelow--Ben Lomond Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1927 Bigelow/Ben Lomond Hotel: three-part commercial block, 4-story rectangular base, 9-story upper ell, 2-story tower at ell nexus; reinforced concrete frame pressed brick, Italian Renaissance Revival, ornamental terra cotta base/upper ell/tower, flat roofs balustrade parapets, storefronts street level, double-hung sash in tall flat-arched bays upper 11 stories, north/west elevations ornamented, south/east plain. Photo p.1: Washington/25th corner, base + ell tower.

## Match decision

Named 'The Bigelow Apratments' point-in score 90, 1575 m2/51x34 m, 12 floors/54 m; accepted.
Anchor = footprint ring vertex-mean (-111.96997065, 41.2203351),
never the NRHP point [-111.97019394499995, 41.22048158600006]. Footprint 1587 m2,
Overture version 4, sources ['OpenStreetMap'], name The Bigelow Apratments,
height 54.0, floors 12. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 47 m, total 54 m. Base 15, ell eave 47, tower/total 54 (Overture h54/12 floors); flat roofs flat.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

balustrade parapets on base/ell/tower (north+west), terra-cotta base bands, storefront piers and canopy/sign bands north+west, cornice brackets, sparse plain south/east windows. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 90000637 Bigelow--Ben Lomond Hotel (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Base/ell/tower massing correct but balustrade parapets, terra-cotta ornament and storefronts simplified
footprintProblem: none
Fix instructions: Add balustrade parapets, terra-cotta base/tower trim, storefront rhythm, plain south/east treatment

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
Largest discrepancy: Terra-cotta ornament simplified and plain south/east elevations have large unrelieved panels; balustrade parapets thin
footprintProblem: none
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Four-story base with arched storefronts, nine-story ell, two-story tower with arched top windows and regular tall bays match photo/Section 7 at az135/225; plain rear elevations are documented, not a defect. Wall texture 0.69/0.50/0.39 pressed brick, cream trim; dark roof planes in elevation renders are painter projection artifacts. Regression: storefronts/balustrade/trim added stage3->5 (13336->16212 tris), window grid regular, no massing lost.
