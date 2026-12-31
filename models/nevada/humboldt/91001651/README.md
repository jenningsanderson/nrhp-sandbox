---
nrhp_ref: 91001651
name: Golconda School
state: nevada
county: humboldt
city: Golconda
address: Jct. of Morrison and Fourth Sts.
gers_id: 9ee3248b-79a0-4452-95cb-c8b8a05b9c36
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.48906055833334
lat: 40.95469525833334
eave_height_m: 4.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001651
anchor:
  lon: -117.48906055833334
  lat: 40.95469525833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000678ef6894d5f5dc026c1c018367a4440fc8f4c874e5f5dc07f202f5a367a4440fb1983f34e5f5dc03980d998327a444061b719b84d5f5dc0d4e87a47327a44408bc0fd254e5f5dc0831035762e7a44404a1cc3ad4c5f5dc0a700bd152e7a44408c53083f4c5f5dc0e19634eb317a44407a617ce24a5f5dc0ab837291317a4440c2b4b97b4a5f5dc0cd7bf722357a44408623a35e4b5f5dc0eb1ed95c357a44400f94803d4b5f5dc0918b2084367a44406d7cdc6d4d5f5dc0fc839213377a4440678ef6894d5f5dc026c1c018367a4440
  bbox:
  - -117.4891938
  - 40.9545314
  - -117.4889211
  - 40.9548058
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001651 — Golconda School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Golconda School (1888, rear wing 1929), Morrison/Fourth Sts, Golconda. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed. One-story wood-frame vernacular, bevel-board siding, wood-shingle roofs, oriented N-S entrance north, three masses: square entry porch flanked shed additions, intermediate hipped roof flared eaves transitioning to stepped-back belfry tower (hipped roof+pole, paired 2/2 windows north with curved head trim, fish-scale shingles above/sides, segmental-arch infilled side openings), central roughly square block parallel double-gable roof two classrooms joined by linking cross gable, lower gable rear addition, two brick chimneys, 2/2 double-hung windows. Concrete-block fire-storage building SE lot NOT modelled.

## Match decision

REASSIGNED by name/size: nearest ML rectangle 61942a41 (145 m2, 23.2 m, score 46.8) rejected as too small/single-mass for three-mass school+belfry; chosen 9ee3248b named 'Golconda School' (409 m2, 218.4 m N, name-sim score 25) T-shaped N-S outline converging with entry+central+rear masses; NRHP point appears offset south to Morrison/Fourth corner. Anchor unverified, identity flagged.
Anchor = footprint ring vertex-mean (-117.48906055833334, 40.95469525833334),
never the NRHP point [-117.48910850683339, 40.9525644581913]. Footprint 409.1 m2,
dist 218.4 m, score 25.0, sources ['OpenStreetMap'],
name Golconda School. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 12.0 m. Eave 4.6/ridge 7.2, belfry top 10.8 m from Photos 1-4 proportion (tallest structure in town); no Overture height on named footprint.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: footprint identity unverified 218.4 m from NRHP point; weak porch/shed additions): entry porch columns/capitals/entablature, belfry fishscale + base bands, shed-addition doors, corner boards. Named-trace identity NOT verified in this round and remains flagged unsure-match in the match decision; no footprint/GERS change made without evidence. Regression: extents unchanged. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 91001651 Golconda School

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3.5/4/4/2.5 = 3.60
Verdict: HELD
Largest discrepancy: Footprint identity unverified: chosen named trace is 218.4 m from NRHP point (score 25), however well its T plan converges; entry porch/shed additions are weak.
footprintProblem: unsure-match

## Assessment
Three masses, double-gable central block, rear wing, stepped belfry with hipped cap/pole, chimneys and regular 2/2 rhythm read well.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Verify named footprint is the schoolhouse vs offset NRHP point (address/imagery) or flag unsure in index; strengthen entry porch and belfry paired windows/fishscale.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/4/4/2.5 = 3.70
Verdict: HELD
Largest discrepancy: Footprint identity remains unverified: the named 'Golconda School' trace is 218.4 m from the NRHP point (score 25), however well its T plan converges with the three documented masses; anchor unverified.
footprintProblem: unsure-match

Assessment: Three masses, entry porch with columns/capitals/entablature, shed-addition doors, parallel double-gable central block, rear wing, stepped belfry with paired windows, fishscale/base bands, hipped cap and pole, two chimneys and regular 2/2 rhythm all read against Section 7/Photos 1-4. White clapboard and dark wood-shingle palette correct; foundation slab is oversize for the plan.
Regression/detail check vs stage-3: Openings regular and symmetrical where documented; no regression vs stage 3, porch/belfry detail improved. Belfry silhouette correct (hipped cap + pole, no spire).
