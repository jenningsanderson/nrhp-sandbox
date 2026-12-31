---
nrhp_ref: 262354
name: S.P.M.D.T.U. Concilio Superior
state: colorado
county: conejos
city: Antonito
address: 603 Main St.
gers_id: a6cf7122-0eb5-4b03-95dd-00bfc57302bc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.009186525
lat: 37.0764512
eave_height_m: 6.1
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000322
sculpt: sculpt.py
anchor:
  lon: -106.009186525
  lat: 37.0764512
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000008db995393805ac0c492173ec7894240f69dba4d93805ac00f385cf5ca89424040ad58b299805ac0aa2a3410cb8942401d4aa3b899805ac05e85ef58c789424008db995393805ac0c492173ec7894240
  bbox:
  - -106.0093824
  - 37.0763929
  - -106.0089907
  - 37.0765095
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000322 — S.P.M.D.T.U. Concilio Superior

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; lettering not modelled. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1925 Hispano fraternal hall 54x127ft, 20ft adobe stucco walls, concrete foundation, parapet obscuring gabled east facade, metal Pro-Panel front-gable roof exposed rafters, 2 adobe chimneys, east facade 4 pilasters ball finials 3 bays recessed entry, painted lettering (not modelled). Photo 1 viewed: white hall, parapet front, long side.

## Match decision

Chosen GERS `a6cf7122-0eb5-4b03-95dd-00bfc57302bc` v4, score 32.2, dist 7.8 m,
area 436.5 m², name None, sources ['Microsoft ML Buildings']. nearest 7.8m; Palace Hotel same candidate rejected for Palace (named footprint used there).
Anchor = footprint ring vertex-mean (-106.009186525, 37.0764512), never the NRHP point [-106.00900893, 37.076322633000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.5×34.7 m block on footprint axes (u at 89.4°,
   front at +v), gable_v roof, eave 6.1 m / total 8.5 m.
2. Openings/features: 3 front bays, 1 floor(s), features: parapet chimney steps.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.35, 0.35, 0.38, 1],
   texture adobe/stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 01000322 S.P.M.D.T.U. Concilio Superior

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: East parapet front with 4 pilasters/ball finials, recessed entry and lettering absent; oversized dark gable roof dominates the white adobe hall and side openings are sparse/tall.
footprintProblem: footprint 34.7x12.5m vs text 38.7x16.5m truncated
