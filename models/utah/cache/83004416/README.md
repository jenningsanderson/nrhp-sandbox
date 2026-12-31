---
nrhp_ref: 83004416
name: Baker, George Washington, House
state: utah
county: cache
city: Mendon
address: 115 N. 100 West
gers_id: 59687e63-0d12-4007-a305-10bfe623d6c1
overture_version: 2
status: finished
held_reason: null
lon: -111.97954925
lat: 41.71025615
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004416
anchor:
  lon: -111.97954925
  lat: 41.71025615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008e45894caffe5bc005bfb277ebda444057de9f9cb2fe5bc0e749e361ebda444093832392b2fe5bc0664925e1e7da4440caea0c42affe5bc083bef4f6e7da44408e45894caffe5bc005bfb277ebda4440
  bbox:
  - -111.9796516
  - 41.7102014
  - -111.9794469
  - 41.7103109
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004416 — Baker, George Washington, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1869 one-story vernacular coursed-rubble stone house, ashlar quoins, originally 2 rooms, symmetrical 6-bay facade with 2 front doors, Greek Revival returns/entablature, plain sills/lintels, full-facade porch removed c.1940s, rear T extension 1870s stone, 1940s lean-to, hooded door coverings (gable + shed). Photo p.1 viewed (6-bay stone facade, 2 doors with hoods). Front taken east to 100 West (inference).

## Match decision

Score 36.0, 4.0 m, margin 12.9; accepted.
Anchor = footprint ring vertex-mean (-111.97954925, 41.71025615),
never the NRHP point [-111.97968601999997, 41.71021340000004]. Footprint 198.6 m2,
dist 4.0 m, score 36.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.0 m. One story scaled from photo; Overture height 4.40 m ML near ridge base.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

6-bay/2-door facade explicit with hooded doors on columns, rear T and lean-to separated by height with openings, side/rear windows, cornice returns, trim thinned.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 83004416 Baker, George Washington, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 36.0 at 4.0 m; identity accepted, quality below bar.

Final scores: 3/3/3/4/3 = 3.20
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: 6-bay/2-door facade not clearly readable; T-extension massing confuses one-story stone house, door hoods weak.
footprintProblem: none
Fix instructions: Make 6 bays + 2 hooded doors explicit, separate rear T/lean-to heights.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Door hoods are flatter/smaller than photo gable/shed hoods and rear T/lean-to heights remain approximate.
footprintProblem: none
Regression check: No regression: explicit regular 6-bay/2-door facade, side/rear rhythm regular, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar exactly; identity accepted score 36.0/4.0 m.
