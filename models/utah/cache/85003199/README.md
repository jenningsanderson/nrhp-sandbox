---
nrhp_ref: 85003199
name: Logan Temple Barn
state: utah
county: cache
city: Logan
address: 368 E. Two Hundred N
gers_id: b25990b8-49cd-4ebe-a01c-0346e70d1283
overture_version: 2
status: finished
held_reason: null
lon: -111.82549985
lat: 41.73470113
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003199
anchor:
  lon: -111.82549985
  lat: 41.73470113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000298c7791d3f45bc0d683937e0cde44403345ca60d6f45bc0b83cd68c0cde444003c12d69d6f45bc0901150e108de4440f907db99d3f45bc0199936d208de4440298c7791d3f45bc0d683937e0cde4440
  bbox:
  - -111.8255866
  - 41.7346442
  - -111.8254131
  - 41.734758
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003199 — Logan Temple Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1897 Logan Temple Barn: two-story square stone building 36x36 ft, pyramid roof with cupola (c.1925), north+south facades 2 sets of double wood doors 1st story (segmental stone arches original, concrete lintels c.1919 garage conversion), west facade residential: central door flanked by 2 windows, hayloft door above; east central window + hayloft door above. Photo p.1 viewed (stone square, pyramid roof, cupola, double doors).

## Match decision

Point-in candidate 169 m2 (17.9x11.0 m) rejected: shape contradicts documented 36x36 ft square; reassigned to exact-name candidate 'Logan Temple Barn' 176 m2 at 40.2 m (name convergence, NRHP point displaced).
Anchor = footprint ring vertex-mean (-111.82549985, 41.73470113),
never the NRHP point [-111.82506084999994, 41.73484620800008]. Footprint 176.5 m2,
dist 40.2 m, score 25.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Logan Temple Barn. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.4 m. 2 stories + pyramid roof scaled from photo vs 11 m square plan.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Shrunk to documented 11x11 m square in trace, cupola enlarged with finial, segmental-arch double doors N/S, hayloft doors, side windows.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85003199 Logan Temple Barn (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Exact-name 'Logan Temple Barn' at 40.2 m vs rejected point-in rectangle: identity proven by name+square form, HELD on footprint fit.

Final scores: 4/4/3/4/2 = 3.40
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Footprint 176.5 m2, 14.4x12.6 m vs documented 36x36 ft (~120 m2, 11x11 m) square; cupola token.
footprintProblem: too-big
Fix instructions: Shrink to 11x11 m square within trace or rematch; enlarge cupola, segmental arches.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 4/4/4/4/3.5 = 3.90
Verdict: PASS
Largest discrepancy: Cupola/segmental arches simplified, but documented 11x11 m square, pyramid roof, enlarged cupola, double doors and hayloft doors all read.
footprintProblem: none
Regression check: No regression: regular doors/windows all faces, square silhouette corrected from stage-3 rectangle.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar; exact-name identity proven and model shrunk to documented plan inside too-big trace, footprint fits building.
