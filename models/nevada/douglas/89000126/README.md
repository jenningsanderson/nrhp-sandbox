---
nrhp_ref: 89000126
name: Jensen, Arendt, House
state: nevada
county: douglas
city: Gardnerville
address: 1431 Ezell St.
gers_id: 03b32f41-b1b2-4bb5-9158-c896ccc5cde0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.74222433333334
lat: 38.942092
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000126
anchor:
  lon: -119.74222433333334
  lat: 38.942092
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000994528b682ef5dc0d6e5948098784340994528b682ef5dc05b608f89947843400c21e7fd7fef5dc05b608f89947843400c21e7fd7fef5dc0ef75525f967843401212691b7fef5dc0ef75525f967843401212691b7fef5dc0d6e5948098784340994528b682ef5dc0d6e5948098784340
  bbox:
  - -119.742353
  - 38.942033
  - -119.742133
  - 38.942154
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000126 — Jensen, Arendt, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). Arendt Jensen House 2-story narrow wood siding cornerboards stylized capitals, 3x2 bay paired 1/1 sash hoods/sills, projecting central bay SW under central gable dormer, entry sidelights/transom, full 1st-story porch Neo-Classical columns turned balusters flat roof dentil cornice balustrade, semicircular SE porch, brick exterior-end chimneys corbelled caps. Garage NE not modelled (Photo 1).

## Match decision

score 36.2 at 3.8m margin 16.7. Chosen 03b32f41-b1b2-4bb5-9158-c896ccc5cde0 v2, 227.2 m2, dist
3.8 m, score 36.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 3.8m']. Anchor = footprint ring vertex-mean (-119.74222433333334, 38.942092),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 16.8x11.8 m
   (frame u at 180 deg) + wings/roof per evidence.
2. Openings/features: 3 front / 2 side bays,
   2 stories, principal entry.
3. Materials/refinement: clapboard texture, palette from text/photos,
   features: porch, balcony, dormer, chimneys2, bay; sign lettering not modelled.

Heights: eave 6.8 m, total 9.6 m (text/photos;
Overture height 5.10815954208374). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: projecting central bay full height under enlarged central gable dormer, full porch with flat roof/dentils/balustrade/Neo-Classical columns, semicircular SE porch, paired sash with hoods, cornerboards+capitals, exterior-end chimneys. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 89000126 Jensen, Arendt, House

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 2.90)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Hip roof/dormer/chimneys present but projecting central bay, full porch with dentil cornice/balustrade and semicircular SE porch are on unreadable faces; paired sash/hoods absent.

Fixes for next round:
- Projecting central bay SW under central gable dormer at full scale
- Full 1st-story porch, Neo-Classical columns, turned balusters, flat roof+balustrade; semicircular SE porch
- 3x2 paired 1/1 sash with hoods/sills; cornerboards with stylized capitals

Stage-5 fix applied (sculptor, not a re-judge): projecting central bay full height under enlarged central gable dormer, full porch with flat roof/dentils/balustrade/Neo-Classical columns, semicircular SE porch, paired sash with hoods, cornerboards+capitals, exterior-end chimneys. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.00)

footprintFit: 3.5
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Central bay/porch/semicircular SE porch are at the render edge and not legible; visible side walls are blank with sparse paired sash.
