---
nrhp_ref: '87001589'
name: Teton County Courthouse
state: idaho
county: teton
city: Driggs
address: Main St.
gers_id: 8bb94ccf-75cc-484d-9ba5-d6fa5248ba94
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.11050575
lat: 43.724223625
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001589
sculpt: sculpt.py
anchor:
  lon: -111.11050575
  lat: 43.724223625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000044dfddca12c75bc0b66ad784b4dc454044dfddca12c75bc05beb8b84b6dc45408466d7bd15c75bc05beb8b84b6dc45408466d7bd15c75bc0170fef39b0dc4540815f234910c75bc047938b31b0dc4540815f234910c75bc0ec134031b2dc4540d39ffd4811c75bc0bd8fa339b2dc4540d39ffd4811c75bc0e5ee737cb4dc454044dfddca12c75bc0b66ad784b4dc4540
  bbox:
  - -111.11070251464844
  - 43.72412109375
  - -111.11036682128906
  - 43.724327087402344
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001589 — Teton County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive nearest-footprint match. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1924 detached two-story Classical Revival/Prairie courthouse, rectangular plan with compatible rear addition, five-bay front centered entrance, orange-red brick common bond, flat roof, concrete cornice/capping/sills/lintels/inset entrance surround, concrete capitals/dropped corner ornament on outset corner pilasters, soldier/rowlock brick courses above watercourse and below cornice, replacement 1/1 sash approximating 10/1, double entry doors. Photo from west/southwest viewed.

## Match decision

Chosen GERS `8bb94ccf-75cc-484d-9ba5-d6fa5248ba94` v3, true dist 6.6 m,
area 453.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest footprint 6.6 m, 453.6 m2 L-shaped 26.8x21.3 m; front block west on Main St with rear addition east, fits nomination. Assumptive nearest<=25 m flagged (road Main St).
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-111.110505750, 43.724223625), never the NRHP point
(-111.11065135799998, 43.72437939900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.3×26.8 m envelope on footprint axes
   (u at 90°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.6 m / total 8.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Rear addition lowered to 5.4 m and set in from both sides so the two-storey five-bay front reads; front windows added with concrete sills/lintels, inset entry surround, corner pilaster capitals with dropped ornament, soldier/rowlock bands; side windows restricted to front block. ASSUMPTIVE nearest-footprint identity cap remains.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

Front and side windows rebuilt as wider grouped pairs of sash per bay with wide concrete sills/lintels; wall strengthened to orange-red brick; upper windows, soldier course and cornice restacked so the bands no longer bury the upper window heads. ASSUMPTIVE nearest-footprint identity cap remains.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 87001589 Teton County Courthouse

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.5 openings=3.5 features=3.0 materials=3.5 footprint=3.0 mean=3.30
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Rear addition is nearly full-height and merges with the front block, flattening the two-storey five-bay Classical Revival/Prairie front; corner pilaster capitals/dropped ornament are token boxes.
footprintProblem: unsure-match

Identity: ASSUMPTIVE nearest-footprint match at 6.6 m, 453.6 m2 L-shaped, front block west on Main St with rear addition; road/dimension convergence only - flagged.

Notes: Flat roof, cornice/watercourse bands, centred entry and regular five-bay openings present in sculpt. Orange-red brick palette plausible. Silhouette from west/southwest photo is broadly right but addition should be subordinate.

Fixes for next round: Lower/set back rear addition, concrete sills/lintels/entry surround, pilaster capitals; confirm identity beyond nearest-footprint rule.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/3.5/3.5/3.0/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Rear addition lowered/set in and five-bay front with entry surround, bands and pilaster capitals now reads, but windows are narrow singles vs wider grouped sash in photo and brick is grey-beige not orange-red. ASSUMPTIVE nearest-footprint identity cap applies.
footprintProblem: unsure-match

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Grouped sash and orange-red brick fixed with bands clear of window heads, but addition slab/entry weak and assumptive nearest-footprint identity cap stands
footprintProblem: unsure-match
