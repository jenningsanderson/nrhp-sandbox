---
nrhp_ref: 525277
name: Anderson, Martin, House
state: utah
county: box_elder
city: Brigham City
address: 105 N 300 W
gers_id: 74b2f15e-de6d-430a-96fd-22d6438d95b4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.020831725
lat: 41.513297525
eave_height_m: 4.5
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001735
anchor:
  lon: -112.020831725
  lat: 41.513297525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b16f82ca53015cc0e6e03e17b2c1444023b59abf53015cc0c1882249b5c14440450ce0d256015cc074bdc85fb5c1444009675cdd56015cc02ed5bb2eb2c14440b16f82ca53015cc0e6e03e17b2c14440
  bbox:
  - -112.0209268
  - 41.5132474
  - -112.0207366
  - 41.5133476
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001735 — Anderson, Martin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1886/1901 one-and-one-half-story adobe-brick Victorian Eclectic cross-wing, scored plaster, classical details: cornice returns, quoins, Tuscan porch columns; 1901 side ell with truncated hip roof + covered porch faces east to 300 West (primary), 1886 hall-parlor gabled section is projecting wing facing 100 North, 2/2 double-hung sash, dormer. Contributing summer kitchen not modelled. Photos p.1 viewed.

## Match decision

Point-in-footprint, score 90, 169 m2; nearer second candidate (166 m2 north, 5.8 m) rejected as neighbouring house/summer-kitchen lot building since NRHP point lies inside chosen footprint. Top accepted.
Anchor = footprint ring vertex-mean (-112.020831725, 41.513297525),
never the NRHP point [-112.02081102899996, 41.513322972000026]. Footprint 168.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.5 m, total 7.4 m. Eave 4.5/ridge 7.4 m from photo proportion (1.5 stories); Overture height 4.40 m close to eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Strengthened alternating quoins at all corners and cornice returns at the gable; solid east porch roof on enlarged Tuscan columns; larger dormer; regular 2/2 sash rhythm on both sections/elevations.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 02001735

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.30)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: 1901 hip-roof ell + 1886 gabled wing and east porch read, but quoins, cornice returns, Tuscan columns and dormer are weak; openings sparse.

Fixes (next round, stage 5+): Strengthen quoins/cornice returns; porch columns; dormer; 2/2 sash rhythm on both sections.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Quoins/cornice returns/dormer remain weak; east porch reads but openings sparse on both sections.
footprintProblem: none

Justification: Hip ell + gabled wing + Tuscan porch verified multi-angle; no regression. Just below bar.
