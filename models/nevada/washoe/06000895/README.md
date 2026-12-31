---
nrhp_ref: 06000895
name: Robison House
state: nevada
county: washoe
city: Sparks
address: 409 13th St.
gers_id: cfc779dd-f598-4ba6-be4b-6b7825615b3d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.75970306923077
lat: 39.53713201923077
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000895
sculpt: sculpt.py
anchor:
  lon: -119.75970306923077
  lat: 39.53713201923077
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000001b000000033ee4d29df05dc09c251296c2c44340d9be36d19df05dc0cc33e5f9c2c443405c3e92929ef05dc007f07101c3c4434020f532e59ef05dc05beecc04c3c443404974e0e69ef05dc0b467e091c2c4434079c7ce809ff05dc019a31a9bc2c44340b4249b06a0f05dc04322c89cc2c44340d282610aa0f05dc0024ddfc6c1c4434084f9861da1f05dc0fc47f0d0c1c443406096d123a1f05dc0df066b52c0c44340fbb6bb62a1f05dc009861854c0c4434096928a6ba1f05dc010d9f62cbec44340e301c00ca1f05dc0bcda9b29bec4434067e613c39ff05dc004a1061dbec4434025c9737d9ff05dc0b1a2ab19bec443407fccbd769ff05dc0569929adbfc44340c1a7debf9ef05dc0b09c73a6bfc443402ce807bf9ef05dc056c73bd1bfc44340afe0c84d9ef05dc06e090acdbfc44340a3bfe14f9ef05dc0b6453e54bfc44340b5e8537d9df05dc0e6c9da4bbfc443402c4a647a9df05dc092b1dafcbfc44340215a2bda9cf05dc0ebb424f6bfc443407a5d75d39cf05dc0142e9a84c1c443401b9a571a9df05dc0d36c1e87c1c44340687cba159df05dc06169858ec2c44340033ee4d29df05dc09c251296c2c44340
  bbox:
  - -119.7598523
  - 39.5370514
  - -119.7595719
  - 39.5372015
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 06000895 — Robison House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

c.1904 2-story wood Colonial Revival modified rectangle, bays: 2-story left front east, rear north+south bays, elaborate porches front+south massive square posts hipped boxed cornice Tudor/Moorish arches, clapboard sill+belt course, stone foundation/piers brick chimney, copper-tile hipped roof pedimented gables over slant bays modillion cornice kingpost motif, multi-over-one sash, Palladian diamond window over porch, triangular attic windows. Photos PDF not digitized: text-only.

## Match decision

Top cfc779dd score30.6 dist9.4m area267m2 assumptive <=25m; contributing cabin/garage features flagged not modelled.
Chosen GERS `cfc779dd-f598-4ba6-be4b-6b7825615b3d` v3, score 30.6, dist 9.4 m,
area 266.6 m². Anchor = footprint ring vertex-mean (-119.75970306923077, 39.53713201923077),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -8..8 m, v -11..11 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.20 (scores 3.5/3.5/2.5/3.5/3).
5. Fix round: Text-only fixes: pedimented gable over a true slant (canted) front bay with kingpost strip and triangular attic window, Palladian grouping with diamond light over the front porch, triangular attic windows on front/south roof faces, modillion brackets and cornice band at the eave, arched porch spandrels between massive posts, and belt/sill/foundation courses.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.88, 0.85, 0.78, 1] (clapboard), roof [0.45, 0.32, 0.24, 1], accent [0.62, 0.5, 0.4, 1].
Eave 6.6 m, total 9.4 m (nomination/photo proportion;
Overture height 4.963696479797363).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.20); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 06000895 Robison House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/2.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Text-only: pedimented gables over slant bays, Palladian diamond window, triangular attic windows and modillion cornice absent.
footprintProblem: unsure-match

## Assessment
Two-story white Colonial Revival, copper-tile hipped roof, front/south porches and bays modelled from text; assumptive match.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Add pedimented bay gables, Palladian/attic windows, arched porch posts and belt/sill courses.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Text-only fixes: pedimented gable over a true slant (canted) front bay with kingpost strip and triangular attic window, Palladian grouping with diamond light over the front porch, triangular attic windows on front/south roof faces, modillion brackets and cornice band at the eave, arched porch spandrels between massive posts, and belt/sill/foundation courses.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Text-only: Palladian diamond window, triangular attic windows and modillion cornice are tiny/weak, hipped copper-tile roof is a plain slab, and the assumptive match is 9.4 m away.
footprintProblem: unsure-match

Assessment: Pedimented gable over slant bay with kingpost strip, arched porch spandrels between massive posts, belt/sill/foundation courses and clapboard palette follow Section 7; no photo exists to check against.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
