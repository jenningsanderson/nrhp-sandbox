---
nrhp_ref: '78001815'
name: Barela-Reynolds House
state: new-mexico
county: dona_ana
city: Mesilla
address: Off NM 292
gers_id: 0ba430e4-feed-485e-9785-4c3ac43ecc62
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.79587329
lat: 32.27421264
eave_height_m: 5.2
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001815.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001815.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001815
sculpt: sculpt.py
anchor:
  lon: -106.79587329
  lat: 32.27421264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000106ad0e1ebb25ac0050b71f6182340408d857c2bedb25ac0c23d85121c234040ce716e13eeb25ac03820f8ce1e2340403733fad1f0b25ac07530ac2c1b2340403df03158f1b25ac0a5ceed6f1a234040e370e657f3b25ac03505d78118234040a8fc10c0f2b25ac0dc07c5fb16234040d298ff46f1b25ac03505d7811823404049ccfd1ff1b25ac0eeb435221823404002092f66f0b25ac0885f56cd182340403206312befb25ac0e15c68531a23404045ea8722eeb25ac0e89bd9531723404021a17774edb25ac09483d90418234040e6b6d848edb25ac01e81898917234040106ad0e1ebb25ac0050b71f618234040
  bbox:
  - -106.7961025
  - 32.2741389
  - -106.7956471
  - 32.2743777
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001815 — Barela-Reynolds House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (storefronts looking northwest/southwest, interior). c.1850/1903 rambling one-story adobe compound on west side of Mesilla Plaza, two shops separated by a zaguan: north shop adobe plaster with triangular parapet and brick coping, pedimented lintels, two doors and two oversize windows; south Las Viejas cast-iron front with metal bracketed cornice, pitched corrugated-iron roof, flagpole centred over cornice, high plate-glass windows, recessed double-door entry; rear residential quarters and patios.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Score 90 point-in-footprint, 448.0 m2 compound outline; alternative candidates overlap parts of same compound. Accepted.
Chosen primary GERS `0ba430e4-feed-485e-9785-4c3ac43ecc62` v1, area 448.0 m²,
sources ['OpenStreetMap']. Anchor = primary footprint ring vertex-mean
(-106.79587329, 32.27421264), never the NRHP point (-106.79575575699994, 32.27424589100008).

Identity concerns: strong (point-in-footprint); internal compound divisions approximated.

Footprint problem: compound/merged outline (two shops + zaguan + rear residence/patios) on diagonal plaza grid; modelled as storefront block + rear mass.

## Model / stages / palette / heights

Frame: u SE at -52.1deg along plaza frontage, v NE to plaza facade at v=18.1; rear residence southwest to v=-19.3.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 5.2 m / total 6.4 m. Eave 5.2 m/total 6.4 m at south shop parapet/cornice from photos; no Overture height. Inference flagged.
Gaps/inference: cast-iron front detail, bracketed cornice and sign lettering simplified; patios not modelled as voids.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: two plaza storefronts readable: north shop triangular parapet with brick coping and pedimented openings, dark zaguan between, south Las Viejas cast-iron columns, bracketed cornice and plate glass; pyramidal roofs replaced by parapeted flat (north/rear) and pitched corrugated (south). Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Rear residence demoted to 3.6 m and split into two wings around a patio court with portal, windows on all sides and chimneys (was blank merged mass); plaza storefronts unchanged in emphasis. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 78001815 Barela-Reynolds House

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/78001815-sheet.jpg, 78001815-render.png) and compared with nomination Section 7 text (cache-nm6/78001815-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/78001815-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2.5/2/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: Two plaza storefronts separated by zaguan not readable: triangular parapet token, Las Viejas cast-iron front/bracketed cornice/plate glass absent, pyramidal roofs.
footprintProblem: merged

## Evidence critique
Identity point-in-footprint compound. Rear residence/patios merged as blank mass, flagpole thin token.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Two plaza storefronts readable: triangular parapet north, dark zaguan, Las Viejas cast-iron columns/bracketed cornice/plate glass south, parapeted/pitched roofs; rear residence/patios blank merged mass. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Rear residence/patios blank merged mass.
footprintProblem: merged

## Re-judge (stage 6)
Rear residence demoted/split around patio court with portal/windows/chimneys and plaza storefronts (triangular parapet, zaguan, cast-iron columns/cornice/plate glass) readable, but rear masses dominate. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Rear residence/patio masses still blank merged slabs from most azimuths.
footprintProblem: merged
