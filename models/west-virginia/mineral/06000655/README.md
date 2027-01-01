---
nrhp_ref: '06000655'
name: Travelers Rest
state: west-virginia
county: mineral
city: Burlington
address: 1 mi. E of Ridgeville on US 50
gers_id: b5ab58e6-f2dd-452e-9667-aabaabe22335
overture_version: 4
status: finished
held_reason: null
lon: -78.97680795000001
lat: 39.34014461666667
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000655
anchor:
  lon: -78.97680795000001
  lat: 39.34014461666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002711e15f84be53c013edcfea89ab434041d24c9c81be53c0134f2ca688ab43407cd6901381be53c0adab5d6e8bab434098f49c9985be53c0462234828dab43403e33d29c86be53c014c5f53988ab4340d4b3c5da84be53c00eac996b87ab43402711e15f84be53c013edcfea89ab4340
  bbox:
  - -78.9769661
  - 39.3400702
  - -78.9766282
  - 39.340256
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000655 — Travelers Rest

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Stone L-shaped Greek Revival tavern: phase 1 two-story stone block (1827) with cellar, end fireplaces, front/rear 2 windows + centre door first, 3 windows second, paired attic gable windows; 1927 ell two stories plus attic, 5 windows front second, 5 side each floor, porticos and 2-story rear porches removed, slate replaced by tin, cornice returns. Photo: long stone front, metal gable roof, 3 chimneys, regular sash, boarded openings right.


## Match decision

Dist 0.6 m score 39.4, 327.5 m2 L footprint incl. both phases; accepted.
Anchor = footprint ring vertex-mean (-78.97680795000001, 39.34014461666667),
never the NRHP point [-78.97683390199995, 39.340120927000044]. Footprint 327.5 m2,
dist 0.6 m, score 39.4, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.4 m from nomination
description + photo proportion; Overture height 5.056570053100586 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Judge reviews

# JUDGE — 06000655 Travelers Rest

Independent judge (did not sculpt). Evidence: Section 7/photo (stone L-shaped Greek Revival tavern: 1827 two-story block, centre door with 2 windows below/3 above front, paired attic gable windows, end fireplaces; 1927 ell two stories plus attic, 5 front upper and 5 side windows per floor, porticos/rear porches removed, tin roof, cornice returns; photo long stone front, metal gable, 3 chimneys); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | L-plan two stone gabled phases match footprint and photo; foundation slab fills the L void as a terrace. |
| Openings/bays | 3.5 | Phase-1 front 2+door/3 and ell five-window rhythms correct; rear five-bay rows are generic and boarded openings in photo not shown. |
| Features | 3.0 | Cornice bands and chimneys present, but four chimneys against three in photo and paired attic gable windows/cornice returns missing. |
| Materials/color | 3.5 | Stone walls and pale tin roof match photo; stone texture uniform, trim low contrast. |
| Footprint fit | 3.5 | 327.5 m2 L footprint including both phases at 0.6 m, score 39.4; rectangular phase volumes approximate trace. |

Final scores: 4.0/3.5/3.0/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Attic gable windows absent and a fourth chimney added beyond the three photographed.

Specific fix instructions:
- Add paired attic gable windows and cornice returns; verify/remove fourth chimney.
- Regression/detail: regular sash rhythm preserved, gable silhouette correct, removed porticos correctly not rebuilt.

footprintProblem: none
