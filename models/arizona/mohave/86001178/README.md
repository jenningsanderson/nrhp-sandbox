---
nrhp_ref: '86001178'
name: Wright, J. B., House
state: arizona
county: mohave
city: Kingman
address: 317 Spring St.
gers_id: a30649cb-716d-4cfd-b056-9463698f2d95
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05336472
lat: 35.19204758
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001178
sculpt: sculpt.py
anchor:
  lon: -114.05336472
  lat: 35.19204758
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000525cfa3c6b835cc0f48eae2d9798414028507a956b835cc0df026443929841400c9f63f668835cc01502b9c4919841406b4b789d68835cc0bf4ddaaf96984140525cfa3c6b835cc0f48eae2d97984140
  bbox:
  - -114.0534414
  - 35.1919485
  - -114.0532602
  - 35.1921136
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001178 — Wright, J. B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1912 J.B. Wright House (rectory), Neo-Colonial Revival, 1.5 stories 30x40ft, native stone, stone foundation, medium-pitch gable asphalt roof open wide overhangs, simple/multiple double-hung windows, single-lite casement upper story, central entry in portico with 2 square stuccoed columns, concrete window sills/lintels, gable dormer on front roof slope (inventory pp.1-2, photo N). Text not digitized.

## Match decision

Chosen GERS `a30649cb-716d-4cfd-b056-9463698f2d95` v2, score 28.1, dist 11.9 m,
area 244.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score28.1 d11.9m area244.7 margin4.2; nearest<=25m assumptive, courthouse footprint rejected, identity_held.
Anchor = footprint ring vertex-mean (-114.05336472, 35.19204758), never the NRHP point
(-114.05324354399994, 35.19184549100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×9.1 m block on footprint axes (u at -6.6°,
   front at +v), gable_u roof, 2 floor(s), eave 5.8 m / total 8.2 m.
2. Openings/features: front bays [0.2, 0.8], door at t=0.5, 2
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (portico), documented features in sculpt.py Stage 3,
   foundation band; wall texture stone, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): 1.5-story massing (eave 3.6m), plan un-swapped to 30x40ft, 2 square portico columns, dormer/upper casement lowered. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001178 Wright, J. B., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001178-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive footprint 244.7m2 vs 30x40ft plan; modelled 2 full floors vs 1.5 stories
footprintProblem: too-big

## Critique
Native-stone Neo-Colonial rectory, medium gable wide overhangs, portico with 2 square stuccoed columns, front gable dormer, concrete sills/lintels. Render gable+dormer+portico present; height inflated, identity assumptive (margin 4.2).

## Regression / detail check
Openings regular; dormer correct; eave overhang silhouette weak.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001178-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive footprint 244.7m2 vs 30x40ft plan (margin 4.2); dormer/upper casement cluster regressed
footprintProblem: too-big

### Critique
1.5-story massing, plan un-swapped to 30x40ft, 2 square portico columns and lowered dormer fix height inflation. Native stone tan, portico at far edge, roof fins/dormer fragments crude.

### Regression / detail check
Roof detail cluster is a regression vs stage-3 dormer; openings regular, eave overhang weak.
