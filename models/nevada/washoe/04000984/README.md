---
nrhp_ref: 04000984
name: Burke--Berryman House
state: nevada
county: washoe
city: Reno
address: 418 Cheney St.
gers_id: 6a1a901c-52e9-411c-9d87-ff98b573dd72
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.802521025
lat: 39.518498925
eave_height_m: 3.7
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000984.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000984.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000984
sculpt: sculpt.py
anchor:
  lon: -119.802521025
  lat: 39.518498925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000005000000900aad985bf35dc01e3526c45cc24340960f9c8e5bf35dc028d76f815fc2434059c0046e5df35dc05e8e0d935fc24340b8df466f5df35dc0122b48d85cc24340900aad985bf35dc01e3526c45cc24340
  bbox:
  - -119.8025778
  - 39.518456
  - -119.8024632
  - 39.5185417
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 04000984 — Burke--Berryman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1-story wood frame rectangular rock foundation, hipped roof, porch under front gable 2/3 facade simplified entablature steps west, composition shingles, horizontal siding corner boards, shallow bay 3 multi-over-one diamond-lattice windows, door single light, porch gable diamond window, east/west bays, enclosed rear porch. Photo1 white 1-story hip roof porch right.

## Match decision

Top 6a1a901c score27.0 dist13.0m area90m2 assumptive <=25m; 259m2 OSM candidate likely includes neighbours, rejected.
Chosen GERS `6a1a901c-52e9-411c-9d87-ff98b573dd72` v3, score 27.0, dist 13.0 m,
area 90.3 m². Anchor = footprint ring vertex-mean (-119.802521025, 39.518498925),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -4.9..4.9 m, v -4.6..4.6 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.10 (scores 3.5/3/2.5/3.5/3).
5. Fix round: Opened the porch (removed enclosing porch walls; deck, front/side posts, simplified entablature beams, west steps and low side rails under the front gable), modelled diamond-lattice lights in the shallow bay windows and a diamond porch-gable window, plus corner boards and a rock-foundation band.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.9, 0.87, 0.8, 1] (clapboard), roof [0.36, 0.33, 0.3, 1], accent [0.6, 0.52, 0.42, 1].
Eave 3.7 m, total 6.1 m (nomination/photo proportion;
Overture height 6.234111785888672).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.10); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 04000984 Burke--Berryman House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/2.5/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Porch under front gable reads enclosed/glazed; diamond-lattice bay and porch-gable diamond window absent.
footprintProblem: unsure-match

## Assessment
One-story white frame house, hipped roof, rock foundation and side bays present; chosen 90 m2 footprint is assumptive at 13 m.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Open the porch with posts/entablature/steps and model diamond-lattice windows.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Opened the porch (removed enclosing porch walls; deck, front/side posts, simplified entablature beams, west steps and low side rails under the front gable), modelled diamond-lattice lights in the shallow bay windows and a diamond porch-gable window, plus corner boards and a rock-foundation band.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Hipped roof remains oversize over the walls, shallow diamond-lattice bay reads weakly on the side, and the assumptive match is 13.0 m away (score 27.0).
footprintProblem: unsure-match

Assessment: Opened porch under the front gable with posts/entablature/west steps, diamond porch-gable window, corner boards and rock-foundation band match Section 7/Photo 1; white siding palette correct.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
