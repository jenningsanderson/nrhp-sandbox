---
nrhp_ref: '06000557'
name: Burwell Carnegie Library
state: nebraska
county: garfield
city: Burwell
address: 110 S. 7th Ave.
gers_id: 8aeada65-bfb6-4790-9165-882608a8acc2
overture_version: 4
status: finished
held_reason: null
lon: -99.13303364999999
lat: 41.781808
eave_height_m: 5.7
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000557
sculpt: sculpt.py
anchor:
  lon: -99.13303364999999
  lat: 41.781808
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a4bcfb8884c858c061aa99b514e44440a4bcfb8884c858c0ec1516dc0fe44440994528b682c858c0ec1516dc0fe44440994528b682c858c061aa99b514e44440a4bcfb8884c858c061aa99b514e44440
  bbox:
  - -99.1330893
  - 41.781734
  - -99.132978
  - 41.781882
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8f7d9644-1f9c-4599-9eb8-f3b908dd0a9e
  judge_agent: 0f4302f1-42c9-4618-b3d5-a6311682af88
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000557 — Burwell Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1: buff/cherry-red brick, beltcourse, corbelled cornice, west entry projection + steps, paired windows, raised basement. Steel roof modelled as low hip over original flat roof per 1983 alteration note; lettering not modelled.

## Match decision

Chosen GERS `8aeada65-bfb6-4790-9165-882608a8acc2` v4. score 90.0 point-in-footprint, dist 0.0m, area 152.0m2, margin 70.3 over next; 16.4x9.2m vs nomination 15.2x8.2m (entry/overhang). Confident.
Anchor = footprint ring vertex-mean (-99.13303364999999, 41.781808), never the NRHP point [-99.13305611199996, 41.781829121000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 90°), roof per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/entry/steps as documented; lettering not modelled.

Heights: eave 5.7/total 6.7m from raised basement + one story in photo; Overture height 4.71m lower. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm. Mapillary not used for form (NPS text/photos sufficient).

## Judge reviews

# Judge — 06000557 Burwell Carnegie Library (independent judge, did not sculpt)

Evidence: nomination Section 7 + Photos 1/3 from cache-ne1-3; candidate.gltf render
(wall texture not shown by renderer, palette judged from sculpt.py).
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: the low 1983 steel roof sitting behind the corbelled cornice (originally flat tar/gravel) is modelled as a prominent overhanging hip rising 1.0 m above the eave, changing the flat-topped silhouette in Photos 1/3.
footprintProblem: none

Critique: Confident point-in-footprint match (score 90.0, margin 70.3); 16.4x9.2 m footprint
vs nomination ~15.2x8.2 m is plausibly entry/overhang, long axis N-S with west primary facade
correctly oriented. Openings match Section 7 closely: paired windows each side of the west
entry with basement windows below, two large windows north and south, two centred large
windows on the rear east facade with four basement windows, chimney adjacent to the north
rear window. Buff brick, cherry-red corner pilasters and cornice band, concrete beltcourse,
gabled entry projection and six steps are all present; lettering not modelled (acceptable).
Deductions: roof form as above; basement walls are the same buff as the main body rather than
the darker variegated brick below the beltcourse; the south basement entry with its small
frame addition is absent; entry projection is deeper/more enclosed than the shallow gabled
vestibule in the photos.

Regression/detail check: openings regular and symmetric as documented, no overlap defects;
silhouette details checked — chimney documented and correctly placed, no dormers/signage
modelled beyond the entry gable, cornice/pilaster accent colour reads correctly in render.
