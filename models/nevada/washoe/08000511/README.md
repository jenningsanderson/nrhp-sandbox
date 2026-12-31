---
nrhp_ref: 08000511
name: Veterans of Foreign Wars Building
state: nevada
county: washoe
city: Reno
address: 301 Burris Ln.
gers_id: 1a250a23-396c-4d0c-8ba2-a98f59e3e3b2
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.79953706250001
lat: 39.4894952125
eave_height_m: 2.9
total_height_m: 3.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000511
sculpt: sculpt.py
anchor:
  lon: -119.79953706250001
  lat: 39.4894952125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 010300000001000000090000000f208d5429f35dc024534f30adbe4340ee7bd45f2ff35dc0ef9bb11eadbe4340f480c3552ff35dc07cb779e3a4be43406dacc43c2bf35dc0a03138efa4be4340432d173b2bf35dc0d61c2098a3be4340cce5ab892af35dc0945ba49aa3be434073e261902af35dc09df17d71a9be43405c02f04f29f35dc086afaf75a9be43400f208d5429f35dc024534f30adbe4340
  bbox:
  - -119.7997665
  - 39.4893675
  - -119.7993965
  - 39.4896603
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 08000511 — Veterans of Foreign Wars Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

VFW Hall 1-story vernacular partially underground L footprint minimal profile, covered stairs north+west, ramp south, flat roof wood trim Mansard reference, concrete-block walls avg 6ft above ground, brick chimneys SE+centre 9ft, horizontal casements E1 N2 W3 S2, flagpole obelisk platform south. Photos PDF not digitized: text-only.

## Match decision

Top 1a250a23 score58.5 dist2.6m area802m2 name Veterans of Foreign Wars; L modelled inside footprint.
Chosen GERS `1a250a23-396c-4d0c-8ba2-a98f59e3e3b2` v3, score 58.5, dist 2.6 m,
area 801.9 m². Anchor = footprint ring vertex-mean (-119.79953706250001, 39.4894952125),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -15..15 m, v -14..14 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.10 (scores 3/3/2.5/3/4).
5. Fix round: Text-only fixes: reduced roof overhang/slab into low hipped Mansard-reference trim roofs over both L wings, raised wall reading, corrected casement counts (E1 N2 W3 S2), covered stairs north and west (steps, posts, shed covers), stepped south ramp with rail, and a tapered obelisk platform with plaque beside the flagpole.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.72, 0.68, 0.6, 1] (ashlar), roof [0.42, 0.36, 0.3, 1], accent [0.52, 0.3, 0.22, 1].
Eave 2.6 m, total 3.6 m (nomination/photo proportion;
Overture height 3.427356243133545).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.10); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 08000511 Veterans of Foreign Wars Building

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: Text-only: roof is an oversize slab over squat walls; covered stairs, ramp and Mansard-reference trim absent.
footprintProblem: none

## Assessment
L-plan partially-underground hall, flat roof, brick chimneys, horizontal casements and flagpole present on named footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Reduce roof overhang, raise wall reading, add covered stairs/ramp/obelisk platform.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Text-only fixes: reduced roof overhang/slab into low hipped Mansard-reference trim roofs over both L wings, raised wall reading, corrected casement counts (E1 N2 W3 S2), covered stairs north and west (steps, posts, shed covers), stepped south ramp with rail, and a tapered obelisk platform with plaque beside the flagpole.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Text-only: L-plan roofs remain oversize flat slabs over squat walls; covered stairs, ramp and obelisk platform are tiny against the 802 m2 footprint.
footprintProblem: none

Assessment: Low Mansard-reference trim roofs, corrected casement counts (E1 N2 W3 S2), covered north/west stairs, stepped south ramp with rail, brick chimneys and flagpole/obelisk follow Section 7.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
