---
nrhp_ref: 93000685
name: Ely L. D. S. Stake Tabernacle
state: nevada
county: white_pine
city: Ely
address: 900 Aultman St.
gers_id: 0baa75d3-3042-47cb-b2d0-71d01041267a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.88854702500001
lat: 39.24896955
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000685.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000685.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000685
anchor:
  lon: -114.88854702500001
  lat: 39.24896955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f3aca415dfb85cc053cf8250de9f43405930968edeb85cc073840ce4d99f43404e18833ddcb85cc0e4af7f8dda9f434089754fc3dcb85cc0a08037eede9f434072361d01dcb85cc0ffe49425df9f434071a94a5bdcb85cc0fdaa121be29f43409359187de0b85cc087c267ebe09f4340f3052d24e0b85cc0d6f55503de9f4340f3aca415dfb85cc053cf8250de9f4340
  bbox:
  - -114.8887017
  - 39.248837
  - -114.888428
  - 39.2490877
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 4ebc4abd-c5a7-48c2-9289-ea4e9dcbc2d1
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000685 — Ely L. D. S. Stake Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1927-28 Ely LDS Stake Tabernacle T-shaped 2-story brick Colonial Revival, gable roof base of T hip across top, main entry gable end Palladian doorway hexagonal multi-lite window above, alternating concrete/brick quoins cornice returns dentiled cornice asphalt shingles, arched+rectangular multi-lite sash keystones, gallery row rear (Photo 1).

## Match decision

score 34.5 at 5.5m margin 16.4. Chosen 0baa75d3-3042-47cb-b2d0-71d01041267a v3, 411.7 m2, dist
5.5 m, score 34.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 5.5m']. Anchor = footprint ring vertex-mean (-114.88854702500001, 39.24896955),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 19.5x22.2 m
   (frame u at -170 deg) + wings/roof per evidence.
2. Openings/features: 3 front / 5 side bays,
   2 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: arch, band, steps, crossgable; sign lettering not modelled.

Heights: eave 6.8 m, total 9.8 m (text/photos;
Overture height 5.610398769378662). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 fix (2026-12-30, per JUDGE.md)

True T massing from footprint: hip across top bar, gable along stem; Palladian doorway + hexagonal (disc-approx.) window on stem gable end; alternating concrete/brick quoins, dentiled cornice with returns, arched/rectangular keystoned sash, gallery row on bar rear, west-wing second entrance.

Same-agent regression/detail check (not independent, no new scores): stage-5 render compared with stage-3; window regularity/bay rhythm and silhouette details checked against nomination text; no generic all-elevation grid reintroduced, no regular windows made irregular. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 93000685 Ely L. D. S. Stake Tabernacle

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 3.0 (mean 2.60)

footprintFit: 3.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: T-plan is distorted into overlapping slabs under an oversized hip; gable-end main entry with Palladian doorway and hexagonal window is absent.

Fixes for next round:
- Rebuild T massing: gable roof on stem, hip across top of T, entry on gable end
- Palladian doorway + hexagonal multi-lite window above; arched/rectangular sash with keystones
- Alternating concrete/brick quoins, dentiled cornice with returns; gallery row rear

## Stage-5 fix (2026-12-30)

True T massing from footprint: hip across top bar, gable along stem; Palladian doorway + hexagonal (disc-approx.) window on stem gable end; alternating concrete/brick quoins, dentiled cornice with returns, arched/rectangular keystoned sash, gallery row on bar rear, west-wing second entrance.

Regression/detail pass by the fixing agent (same-agent, labelled as such; NOT an independent re-judge and no new scores claimed): stage-5 candidate rendered and compared with stage 3 for over-complication/regression, window regularity and silhouette details. Verdict remains **HELD** pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 2.5, footprint fit 3.0 (mean 2.90)

footprintFit: 3.0
footprintProblem: false

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: T-plan and Palladian entry improved, but hexagonal window/quoins are small, roof mass remains oversized and brick reads pale beige.
