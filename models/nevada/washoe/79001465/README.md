---
nrhp_ref: 79001465
name: Hawkins House
state: nevada
county: washoe
city: Reno
address: 549 Court St.
gers_id: ae9be868-e35a-40d2-a1a7-bd57fbda38a8
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81963095833333
lat: 39.52213924166667
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001465
sculpt: sculpt.py
anchor:
  lon: -119.81963095833333
  lat: 39.52213924166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000d0000008d4c762277f45dc0a5a487a1d5c24340b256a30d76f45dc0e26c848fd2c24340be4c142175f45dc0acc95356d3c2434000b26bd674f45dc094731882d2c2434012de793d73f45dc05e8830d9d3c24340d178228873f45dc075de6badd4c24340a8cefe9b72f45dc0ab7b6473d5c243405a4524af73f45dc085f53581d8c243408f835cf374f45dc0277d6b71d7c243404719164875f45dc0e5e90198d7c24340234097ba75f45dc009da8937d7c2434035947fd275f45dc0fd1763bbd6c243408d4c762277f45dc0a5a487a1d5c24340
  bbox:
  - -119.8197714
  - 39.5220492
  - -119.8194952
  - 39.5222322
publishable: false
footprint_problem: unsure-match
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
---

# 79001465 — Hawkins House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Hawkins House 1911 2.5-story Georgian red brick Flemish bond white wood trim, imposing portico composite/Doric columns full entablature second-level railing, square plan central stair, rectangular long axis E-W, full basement, attic servants dormers. Photo1 brick mansion portico balcony dormers.

## Match decision

Top ae9be868 score30.0 dist10.0m area278m2 assumptive <=25m accepted.
Chosen GERS `ae9be868-e35a-40d2-a1a7-bd57fbda38a8` v3, score 30.0, dist 10.0 m,
area 278.5 m². Anchor = footprint ring vertex-mean (-119.81963095833333, 39.52213924166667),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -8..8 m, v -10..10 m
   at -61°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.52, 0.28, 0.21, 1] (brick), roof [0.34, 0.31, 0.29, 1], accent [0.92, 0.9, 0.84, 1].
Eave 7.4 m, total 10.8 m (nomination/photo proportion;
Overture height 6.0627360343933105).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/3.5/2.5/3.5/3 = 3.10 HELD. Largest discrepancy: Portico on short end not long front; dormers black blocks, entablature/railing weak.
Fix: Long axis swapped, portico centred on long front, capitalled columns, entablature, dense 2nd-level railing, proper dormers, dark glass.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).

## Judge reviews

# Judge review — 79001465 Hawkins House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3.5/2.5/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Imposing portico reads on the short end rather than the long front; dormers are small black blocks and entablature/railing weak.
footprintProblem: unsure-match

## Assessment
Georgian red-brick 2.5-story block, hipped roof, chimneys and dormers present; assumptive 10 m match.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Reorient/centre portico on long facade with composite/Doric columns, entablature and second-level railing.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58; not a re-judge)

Applied: Long axis swapped, portico centred on long front, capitalled columns, entablature, dense 2nd-level railing, proper dormers, dark glass.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm (no irregular/overlapping additions); silhouette features checked against Section 7 (tower/spire/dormer/porch forms as documented, no statue/spire confusion); generic undocumented detail removed where noted; massing shrunk/recomposed inside footprint where judge flagged too-big/wrong-shape. Candidate = rounds/stage-5.gltf, package rebuilt. Verdict remains HELD pending independent re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Portico still reads at the edge/short face in render rather than imposing on the long front, dormers are plain blocks, and the assumptive match is 10.0 m away.
footprintProblem: unsure-match

Assessment: Capitalled portico columns with entablature and dense second-level railing, proper dormers, dark glass and red-brick/white-trim palette match Section 7/Photo 1; openings regular.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
