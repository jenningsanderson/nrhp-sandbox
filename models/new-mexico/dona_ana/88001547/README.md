---
nrhp_ref: '88001547'
name: Foster Hall
state: new-mexico
county: dona_ana
city: Las Cruces
address: SE corner of S. Horseshoe and Sweet, NMSU
gers_id: bc6e0d11-5580-491b-8437-b183c4185b8d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.7529868
lat: 32.28138034
eave_height_m: 9.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001547.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001547.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001547
sculpt: sculpt.py
anchor:
  lon: -106.7529868
  lat: 32.28138034
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000029000000c026c68d36b05ac04c91d7de02244040d9caf04435b05ac0a4cd27e1f823404004f74dab32b05ac068531ad6f923404045e6dbcc32b05ac03811fddafa23404064647f8f30b05ac026e88aadfb234040052e347c30b05ac014f36217fb234040e25d899b2eb05ac02c1b8cc7fb2340403673edb02eb05ac020c9f66bfc234040c04b5fbe2bb05ac0fbbec980fd23404060cd5c3b2cb05ac0d019074d012440408ad640a92cb05ac0536eec2301244040c5d7e8e62cb05ac0b7ff120203244040efe0cc542db05ac0cf13cfd902244040b9b365af2db05ac080b2ce9d052440403bba5ba32fb05ac02dce18e60424404041ed5cbd2fb05ac074a8f0b10524404052f98d6530b05ac06e47dd730524404082ab3c8130b05ac0869d184806244040a7fd20dc2eb05ac0141049e3062440407d957cec2eb05ac0de10f461072440408f8d40bc2eb05ac014c8917307244040001874e72eb05ac079a16fc108244040005d8f1d2fb05ac0196b24ae08244040ca0116542fb05ac0f51840530a244040fa1285f12eb05ac08a0629780a244040b8f248722fb05ac04c5299620e2440405beb8b8436b05ac041de61c90b244040084cf10236b05ac00215e9d907244040fca0d39835b05ac0c0817f00082440406857c62b35b05ac0ce69bbae042440406f34db7033b05ac098987851052440408c1cd8e033b05ac0676490bb082440400411f3f631b05ac0d18a146f0924404040715bb631b05ac091459a7807244040753f02da31b05ac0444c2e6b07244040b1cd7cbd31b05ac0c7bab88d062440408d0ea37b31b05ac0a36e0ca6062440403ab4233031b05ac03f53af5b042440409e87c90a34b05ac034d93f4f032440401500e31934b05ac02e5e87c503244040c026c68d36b05ac04c91d7de02244040
  bbox:
  - -106.7533297
  - 32.2810327
  - -106.7526699
  - 32.281689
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

# 88001547 — Foster Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read (Photos PDF not digitized; text-only evidence). 1930 2.5-story Spanish Colonial Baroque masonry/stucco hall, hip mission-tile roof with overhang and rafter extensions, 2/2 metal double-hung windows, relief over north main first-floor fenestration, ornate arched entry with glazed polychrome tile, cornice urns at ends above entry, large south addition. Main facade north.

Nomination availability: Text PDF digitized and read; Photos PDF not yet digitized (placeholder) — text-only evidence.

## Match decision

Score 62.6, dist 2.4 m, Overture name exact 'Foster Hall', 2,556.9 m2 merged outline including large south addition confirmed by nomination. Accepted with merged-outline flag.
Chosen primary GERS `bc6e0d11-5580-491b-8437-b183c4185b8d` v2, area 2556.9 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.75298680, 32.28138034), never the NRHP point (-106.75316112599995, 32.281383912000024).

Identity concerns: strong (name exact, distance).

Footprint problem: merged original hall + large south addition (40-point outline); modelled as north hip-roofed block + central mass + south addition mass.

## Model / stages / palette / heights

Frame: u ENE at 12.2deg, v NNW; north main facade v=31.5, original block north/central, south addition to v=-32.3.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 8.5 m / total 10.8 m. Eave 8.5 m/total 10.8 m from 2.5-story form; Overture height 9.61 m between eave and ridge.
Gaps/inference: polychrome tile entry and relief simplified; urns as blocks; rafter extensions omitted.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: ornate arched polychrome-tile entry surround with relief blocks, cornice urns at both ends, relief band; south addition lowered/parapeted so original 2.5-story mission-tile hall reads; paired sash; stucco/tile colours. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Original hall raised (eave 9.2 m, ridge 11.6 m), cornice/urns/relief lifted with it; south additions demoted hard to 5.2-5.6 m, plainer parapets, smaller/fewer windows, so the hall reads first. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 88001547 Foster Hall

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/88001547-sheet.jpg, 88001547-render.png) and compared with nomination Section 7 text (cache-nm6/88001547-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/88001547-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2.5/2/3.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Ornate arched polychrome-tile entry, cornice urns and relief absent; original 2.5-story hall reads low beside dominant south addition.
footprintProblem: merged

## Evidence critique
Mission tile hip roofs good, identity exact-name. Windows tiny/sparse, merged addition outline 2,556.9m2.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Arched polychrome entry, cornice urns, relief band, paired sash and mission tile roof present on original hall; huge flat south addition slab still dominates and original reads low/small. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 2.5/3/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Dominant merged south addition slab dwarfs original hall.
footprintProblem: merged

## Re-judge (stage 6)
Original hall raised with arched polychrome entry, cornice urns, relief band, paired sash and mission tile roof; additions demoted/plainer but remain dominant slab. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Huge merged south addition slab still dwarfs original hall in area.
footprintProblem: merged
