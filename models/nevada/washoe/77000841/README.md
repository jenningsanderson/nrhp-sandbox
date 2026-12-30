---
nrhp_ref: 77000841
name: Mount Rose Elementary School
state: nevada
county: washoe
city: Reno
address: 915 Lander St.
gers_id: 77c504d7-89c4-4a22-adaa-1231a3d3a06f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81582226666667
lat: 39.515334145833336
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000841.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000841.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000841
sculpt: sculpt.py
anchor:
  lon: -119.81582226666667
  lat: 39.515334145833336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000019000000c082ead536f45dc05a4b0169ffc14340cbf9bda838f45dc0f40fc75fffc143403c3fd69d38f45dc003a21639fac143409f68684d3df45dc0bcad9921fac1434070cdc2433df45dc05fb7088cf5c14340ae6de58038f45dc0a6ab85a3f5c14340b372d47638f45dc0ccdbc7c0f0c14340a383e45336f45dc05b96afcbf0c14340bbc5b24f36f45dc074266daaeec143403dcca84338f45dc00feb32a1eec14340f5ee343e38f45dc069e04735ecc143403333333333f45dc0da53724eecc143407b10a73833f45dc074547fceeec14340dfa1cd1635f45dc00f1945c5eec14340c75fff1a35f45dc079af5a99f0c14340986e6d3c33f45dc0deea94a2f0c14340bce82b4833f45dc0caaf7a1bf6c143408b5bbba335f45dc01176e50ef6c143409177b3ab35f45dc0218dafe2f9c1434069d3c73233f45dc045076eeef9c143408c4d863e33f45dc089fdaf84ffc1434068fba1e334f45dc0b9814c7cffc14340989647ed34f45dc099ccc2e803c24340f01d90df36f45dc0349188df03c24340c082ead536f45dc05a4b0169ffc14340
  bbox:
  - -119.8162416
  - 39.515021
  - -119.8156249
  - 39.5157443
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000841 — Mount Rose Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Mount Rose School 1912 Mission Revival Y plan small south wing, axes E-W+NW, faces Lander east, symmetrical wings raised entry deck 10 risers fountain, stucco brick, gable main wings shed entry arcade, 160x172ft 1 story, arcade round/elliptical arches string course, medallions, bell towers dome roofs, 1938 south addition. Photo1 entry arcade towers sign panel.

## Match decision

Top 77c504d7 score39.3 dist0.7m area2035m2 score>=34; Y plan approx inside footprint, flagged.
Chosen GERS `77c504d7-89c4-4a22-adaa-1231a3d3a06f` v3, score 39.3, dist 0.7 m,
area 2035.3 m². Anchor = footprint ring vertex-mean (-119.81582226666667, 39.515334145833336),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -26..26 m, v -39..39 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.86, 0.8, 0.7, 1] (stucco), roof [0.48, 0.34, 0.26, 1], accent [0.7, 0.58, 0.46, 1].
Eave 5.6 m, total 8.6 m (nomination/photo proportion;
Overture height 7.980194091796875).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/2.5/3/3/3.5 = 3.00 HELD. Largest discrepancy: Detached arch fragments float beside Y plan; entry arcade/sign/Mission detail weak.
Fix: Y junction filled (no gap windows), symmetrical wings, entry arcade arches/columns, medallions, string courses, sign panel, 10-riser steps.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).

## Judge reviews

# Judge review — 77000841 Mount Rose Elementary School

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/3/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Detached arch fragments float beside the Y plan; entry arcade/sign panel and Mission Revival detail weak.
footprintProblem: wrong-shape

## Assessment
Y-plan wings, domed bell towers, entry deck/arcade and stucco/tile palette approximated inside good footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Remove floating fragments, rebuild symmetrical Y/entry arcade, medallions and string course.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58; not a re-judge)

Applied: Y junction filled (no gap windows), symmetrical wings, entry arcade arches/columns, medallions, string courses, sign panel, 10-riser steps.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm (no irregular/overlapping additions); silhouette features checked against Section 7 (tower/spire/dormer/porch forms as documented, no statue/spire confusion); generic undocumented detail removed where noted; massing shrunk/recomposed inside footprint where judge flagged too-big/wrong-shape. Candidate = rounds/stage-5.gltf, package rebuilt. Verdict remains HELD pending independent re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Y-plan roofs overlap as messy intersecting slabs; entry arcade, sign panel, medallions and bell-tower domes read weakly against Photo 1.
footprintProblem: wrong-shape

Assessment: Filled Y junction with symmetrical wings, entry arcade arches/columns, string courses, medallions, sign panel and 10-riser steps are present; detached stage-3 arch fragments removed.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
