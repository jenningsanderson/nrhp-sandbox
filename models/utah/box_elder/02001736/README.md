---
nrhp_ref: 525278
name: Fawson, Alfred and Marie, House
state: utah
county: box_elder
city: Brigham City
address: 66 S 100 W
gers_id: 8d2852d7-1254-4079-b6b5-ebff16ccc567
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.01769202999999
lat: 41.50903234
eave_height_m: 3.9
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001736.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001736.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001736
anchor:
  lon: -112.01769202999999
  lat: 41.50903234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000008a462d8320015cc0274eee7728c14440cc07a98020015cc0c13a8e1f2ac144404eb5166621015cc07f7912222ac14440b9f53f6521015cc0fcae63b72ac144408fb5752623015cc0a3ab19be2ac144402fc4454923015cc0a3ab19be2ac14440b862354c23015cc01ba034d428c14440a120675023015cc092ea3bbf28c144407d0569c622015cc0686b8ebd28c14440dc24abc722015cc0927aaa9e27c14440fa7fd59123015cc051b92ea127c14440b8be599423015cc022b193b025c14440a1269fc321015cc01074b4aa25c1444036e675c421015cc0b7e6334525c14440bfcc1c3721015cc08e67864325c14440f56cb13621015cc0ab668cc525c1444055a6988320015cc0ed2708c325c144409667148120015cc0b6c6568627c144409c55fa6420015cc0b6c6568627c144403d36b86320015cc0274eee7728c144408a462d8320015cc0274eee7728c14440
  bbox:
  - -112.0177966
  - 41.5089497
  - -112.0176019
  - 41.5091169
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001736 — Fawson, Alfred and Marie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1937 one-story brick Colonial Revival residence built on 1879 two-story Mormon tithing office, soft-fired orange brick, cut sandstone water table/lintels with keystones; long symmetrical three-bay west facade, central bay protruding with cross gable and elaborate entrance (sidelights/transom), large multi-pane window each adjoining bay, low roof cornice barely clearing lintels, 1937 rear wings in salvaged brick. Photos p.1 viewed.

## Match decision

REASSIGNED: top 7c90e239 (51 m2, 5.1 m) rejected as small outbuilding/garage NE of point, far too small for long three-bay house+rear wings; chosen 8d2852d7 (236 m2, 7.9 m, score 32.1) house-sized footprint east; <=25 m convergence, identity held.
Anchor = footprint ring vertex-mean (-112.01769202999999, 41.50903234),
never the NRHP point [-112.01786765499998, 41.509025645000065]. Footprint 236.5 m2,
dist 7.9 m, score 32.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.0 m. Eave 3.9/ridge 6.0 m from photo proportion (one story, low cornice); Overture height 3.80 m matches eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Projected central bay further west under a steeper cross gable; sidelight/transom entrance with keystone lintel; keystone lintels and sandstone sills on the large multi-pane adjoining-bay windows; continuous sandstone water table. Reassigned identity remains held.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 02001736

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.70)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Long one-story block is right, but protruding central bay/cross gable and elaborate sidelight entrance barely read; roof reads generic hip, large multi-pane bay windows sparse.

Fixes (next round, stage 5+): Project central bay with cross gable; sidelight/transom entrance, keystone lintels, sandstone water table; large multi-pane windows each adjoining bay; confirm reassigned identity.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Central bay/cross gable and sidelight entrance read in rot2 but low hip roof is generic/oversized; reassigned identity unproven.
footprintProblem: unsure-match

Justification: Keystone lintels/water table added without regression. Identity-held.
