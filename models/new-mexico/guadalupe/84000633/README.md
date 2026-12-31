---
nrhp_ref: '84000633'
name: Moise, Julius J., House
state: new-mexico
county: guadalupe
city: Santa Rosa
address: 400 Capitan
gers_id: de897b1c-4c5f-443f-bb90-321befd60fc8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -104.68384466666667
lat: 34.938783666666666
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000633
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.68384466666667
  lat: 34.938783666666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000badc60a8c32b5ac0e38e37f92d784140be310400c72b5ac0b5a679c7297841401897aab4c52b5ac0b60e0ef626784140ae484c50c32b5ac0978dcef9297841408a7269fcc22b5ac0df6dde382978414020f0c000c22b5ac0cdcea2772a784140badc60a8c32b5ac0e38e37f92d784140
  bbox:
  - -104.684021
  - 34.938689
  - -104.683716
  - 34.938903
publishable: false
---

# 84000633 — Moise, Julius J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1904 Colonial Revival story-and-half house 27x42ft, rusticated sandstone foundation, brick-veneer first floor, clapboard/shingle gambrel ends and dormers, gambrel roof, eave/frieze dividing floors, segmental-arch 1/1 windows, porch on sandstone foundation with Doric columns, oval-window entry door, rear utility room; contributing adobe garage/store 13x30ft south not modelled separately. Photos 2-3 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `de897b1c-4c5f-443f-bb90-321befd60fc8` v2, score 35.1,
dist 4.9 m, area 304.4 m², Overture name
None, evidence ['dist 4.9m']. Score 35.1 dist 4.9m; footprint 23.6x15.1m/304m2 merges house+porch+rear+garage vs 27x42ft=105m2 house; modelled house block centred in footprint. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-104.68384466666667, 34.938783666666666), never the
NRHP point (-104.68375282599999, 34.93890691800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   37°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 3.6 m / total 7.4 m from nomination form,
photo proportion and Overture height 3.781688690185547. Footprint problem:
merged house+porch+garage; oversize. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Gambrel roof rebuilt in two slopes (ridge 7.4->6.7) with clapboard gable ends; porch entablature on Doric columns with capitals, sandstone foundation/deck; oval door light; segmental-arch front windows, larger dormers, dark sash. Merged footprint unchanged.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: House no longer modelled as one oversize red block: clapboard/shingle gambrel ends and dormer cheeks now pale trim with dark shingle courses against the brick-veneer first floor (baseColorFactor carries the brick red); contributing adobe garage/store modelled as a separate low pale volume south of the house with shed roof, wide store opening and door, explaining the merged footprint; duplicate stage-3 porch deleted; sandstone foundation band strengthened.
Systemic material fix: wall colour is now carried as explicit glTF
`baseColorFactor` (evidence WALL colour) with a light material texture via
`write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`, so
walls no longer render beige in texture-blind renderers; roof/trim/accent
materials already carried baseColorFactor and were re-verified.
Regression check vs stage 5: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); FOOTPRINTS, anchor
and GERS unchanged. `rounds/stage-6.gltf` = no-argument `candidate.gltf`
(verified byte-identical). Verdict remains HELD pending independent
re-judge; no new scores claimed here.

## Judge reviews

# Judge — 84000633 Moise House (guadalupe)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/84000633-render2.jpg, sheet
84000633-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.0/2.5/2.0/2.5/2.0 = 2.4
Verdict: HELD
Largest discrepancy: Merged house+porch+garage footprint (304m2 vs 105m2 house) modelled as oversize block
footprintProblem: merged

## Critique

Gambrel form is recognizable, but too steep; dormers read as triangular holes, porch is a side slab without Doric columns/sandstone foundation, brick-veneer vs clapboard/shingle contrast and segmental-arch 1/1 windows absent, oval door missing. Windows pale/sparse. Footprint merged/oversize.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/84000633-s5a.jpg, 84000633-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 84000633-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.0/3.5/2.5/2.0 = 2.9
Verdict: HELD
Largest discrepancy: Merged house+porch+garage footprint is still modelled as an oversize long block
footprintProblem: merged

### Re-judge critique

Two-slope gambrel, larger dormers, Doric porch columns/capitals, sandstone deck/foundation, oval door light and segmental-arch dark windows improve on stage 3. Regression: walls are uniformly red, losing brick-veneer versus clapboard/shingle gambrel-end contrast, and footprint remains merged/oversize (304m2 vs 105m2 house).

## Re-judge (stage 6)
Gambrel, dormers, Doric porch and brick-veneer versus pale clapboard/shingle contrast now read; adobe garage/store is a separate low volume explaining the merged footprint. That volume is blank/detached-looking and footprint remains merged/oversize (304m2 vs 105m2 house).
Re-judge scores: 3.5/3/3.5/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Merged house+porch+garage footprint remains oversize
footprintProblem: merged
