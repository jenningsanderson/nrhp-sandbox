---
nrhp_ref: 74001152
name: Morrill Hall, University of Nevada/Reno
state: nevada
county: washoe
city: Reno
address: University of Nevada campus
gers_id: 3013cf4f-e8fa-43a4-a4b5-3a07e842ee32
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81393414545454
lat: 39.53767967272727
eave_height_m: 9.2
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001152
sculpt: sculpt.py
anchor:
  lon: -119.81393414545454
  lat: 39.53767967272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000c000000ef7b8ad214f45dc0c4115ac5d1c443407817de9b15f45dc039a6dd9ed6c4434054cb31b415f45dc0d46aa395d6c4434004920b291af45dc099863cddd4c4434081542f641af45dc0e65196c6d4c4434058d81d9c19f45dc0ad799ff4cfc44340e2372adc17f45dc0066344a2d0c44340b2b38de417f45dc012c946d6d0c443407d2d9e3017f45dc054e6e61bd1c44340a7f402a216f45dc0b34a4453d1c4434077595d9816f45dc042a90716d1c44340ef7b8ad214f45dc0c4115ac5d1c44340
  bbox:
  - -119.8141108
  - 39.5375963
  - -119.8137709
  - 39.5377997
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

# 74001152 — Morrill Hall, University of Nevada/Reno

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Morrill Hall 1885-86 brick 2 stories mansard wood third story deep basement, Italianate Victorian wood-shingled mansard full dormers, central bell tower Gothic arch, 16ft ceilings. Photo1 brick mansard building central tower, dormers, entry steps.

## Match decision

Top 3013cf4f score17.5 dist22.5m area432m2 name Morrill Hall assumptive <=25m, name confirms.
Chosen GERS `3013cf4f-e8fa-43a4-a4b5-3a07e842ee32` v4, score 17.5, dist 22.5 m,
area 431.8 m². Anchor = footprint ring vertex-mean (-119.81393414545454, 39.53767967272727),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -12.9..12.9 m, v -8.4..8.4 m
   at 14°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.55, 0.34, 0.26, 1] (brick), roof [0.36, 0.34, 0.34, 1], accent [0.82, 0.76, 0.66, 1].
Eave 9.2 m, total 13.8 m (nomination/photo proportion;
Overture height 8.816761016845703).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3.5/3.5/3/3.5/3 = 3.30 HELD. Largest discrepancy: Bell tower cap plain pyramid, mansard hipped, entry portico absent.
Fix: Steep wood-shingle mansard planes + flat top, paired Gothic bell arches, steep cap/finial, columned entry portico, outward mansard dormers.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).

## Judge reviews

# Judge review — 74001152 Morrill Hall, University of Nevada/Reno

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Central bell tower cap reads as a plain pyramid, mansard reads hipped, entry portico absent.
footprintProblem: unsure-match

## Assessment
Brick Morrill Hall with mansard dormers, central tower and arched windows present; name confirms assumptive 22.5 m match.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Model Gothic-arch bell tower, wood-shingled mansard planes and columned entry.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58; not a re-judge)

Applied: Steep wood-shingle mansard planes + flat top, paired Gothic bell arches, steep cap/finial, columned entry portico, outward mansard dormers.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm (no irregular/overlapping additions); silhouette features checked against Section 7 (tower/spire/dormer/porch forms as documented, no statue/spire confusion); generic undocumented detail removed where noted; massing shrunk/recomposed inside footprint where judge flagged too-big/wrong-shape. Candidate = rounds/stage-5.gltf, package rebuilt. Verdict remains HELD pending independent re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Mansard still reads as a hipped slab, bell-tower cap is a plain pyramid, entry portico is small, and the assumptive match is 22.5 m away (name confirms identity).
footprintProblem: unsure-match

Assessment: Steep mansard planes with flat top and outward dormers, paired Gothic bell arches with finial, columned portico and regular arched bays match Section 7/Photo 1; brick/wood-shingle palette correct.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
