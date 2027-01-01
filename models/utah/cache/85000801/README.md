---
nrhp_ref: 85000801
name: Logan Fish Hatchery Caretaker's Residence
state: utah
county: cache
city: Logan
address: 1469 W. 200 North
gers_id: 02ff3557-15a4-4b2f-817d-0fe0b35bc892
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.86914667
lat: 41.7363047
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000801
anchor:
  lon: -111.86914667
  lat: 41.7363047
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000327ac95a9ef75bc0afdb566941de4440669824e0a1f75bc038633d5a41de4440607c2cd8a1f75bc07088a70d3dde444062fe65529ef75bc0e700c11c3dde4440327ac95a9ef75bc0afdb566941de4440
  bbox:
  - -111.8692551
  - 41.7362382
  - -111.8690382
  - 41.7363712
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000801 — Logan Fish Hatchery Caretaker's Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1935 Logan Fish Hatchery caretaker's residence: survey-form description page OCR-illegible (rotated scan) — labelled; form from Photos p.1 viewed: 1.5-story stone cottage, steep cross gables, front gable with bracketed entry hood/porch, paired windows, 2 brick chimneys, side entry porch. Inference: rubble stone walls, shingle roof.

## Match decision

Nearest unnamed 152 m2 at 14.0 m rejected in favour of exact-name candidate 'Logan Fish Hatchery Caretaker's Residence' 259 m2 at 57.2 m (NRHP point displaced; exact OSM name + hatchery site convergence). Size suggests additions merged; cottage modelled in west portion.
Anchor = footprint ring vertex-mean (-111.86914667, 41.7363047),
never the NRHP point [-111.86968785799996, 41.73595798900004]. Footprint 259.0 m2,
dist 57.2 m, score 25.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Logan Fish Hatchery Caretaker's Residence. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 7.0 m. 1.5-story cottage from photo (inference, text illegible).
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Cottage shrunk in merged trace, paired windows, bracketed entry hood, side porch, dormers, openings all elevations. Cottage extent in trace inferred; identity held.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000801 Logan Fish Hatchery Caretaker's Residence (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Exact-name 'Logan Fish Hatchery Caretaker's Residence' at 57.2 m: identity of site proven, footprint merged/too big, so HELD on fit not identity.

Final scores: 3/2/3/4/2 = 2.80
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Exact-name footprint is 259.0 m2/18.0x14.7 m, far larger than stone cottage; cottage-in-west-portion is guess, side/rear elevations blank.
footprintProblem: merged
Fix instructions: Prove cottage extent within merged trace; paired windows, side porch, bracketed hood.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/2 = 3.30
Verdict: HELD
Largest discrepancy: Exact-name site identity proven, but cottage extent inside 259 m2 merged trace is inferred; paired windows/hood/side porch/dormers now present.
footprintProblem: merged
Regression check: No regression: regular paired openings, cross-gable/dormer silhouette matches photo, no floating porch (painter artifact only).
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). HELD on merged footprint fit (<3), not identity.
