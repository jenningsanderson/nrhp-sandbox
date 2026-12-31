---
nrhp_ref: '88001548'
name: Goddard Hall
state: new-mexico
county: dona_ana
city: Las Cruces
address: S. Horseshoe between Espina and Sweet, NMSU
gers_id: a713f23d-5d7b-4822-b63e-d7cbbe50bc32
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.75412956
lat: 32.28141646
eave_height_m: 9.9
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001548
sculpt: sculpt.py
anchor:
  lon: -106.75412956
  lat: 32.28141646
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000059e25c1e46b05ac0aa317c9f05244040127bb2ac45b05ac076fc170802244040cca9ae8d42b05ac0642fca220324404049cb924a42b05ac03bfe0b04012440408b33863941b05ac07011ce5d01244040ba3ebd6342b05ac030a7ba360a2440401459106f42b05ac0b914fcdb0a244040e8267b9546b05ac043d02c640924404059e25c1e46b05ac0aa317c9f05244040
  bbox:
  - -106.7543081
  - 32.281281
  - -106.753981
  - 32.2815814
publishable: false
footprint_problem: merged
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
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001548 — Goddard Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 read (Photos PDF not digitized; text-only evidence). 1913 three-story masonry/stucco hall, hipped French tile roof with overhang and rafter extensions, bell tower forming the west entrance, third-level arched windows with pilasters rising from top of ground floor, 1/1 windows, relief panels below windows, large east addition 1936; ends and west entrance original. Goddard Annex is separate and excluded.

Nomination availability: Text PDF digitized and read; Photos PDF not yet digitized (placeholder) — text-only evidence.

## Match decision

Score 115, Overture name exact 'Goddard Hall', 649.8 m2 L-shaped outline including east addition. Accepted.
Chosen primary GERS `a713f23d-5d7b-4822-b63e-d7cbbe50bc32` v1, area 649.8 m²,
sources ['OpenStreetMap']. Anchor = primary footprint ring vertex-mean
(-106.75412956, 32.28141646), never the NRHP point (-106.75422259499999, 32.28136916300008).

Identity concerns: strong (name exact).

Footprint problem: L-shaped merged outline (original + 1936 east addition); modelled as main hip block + south-east addition mass + west tower.

## Model / stages / palette / heights

Frame: u ENE at 12.6deg (west bell-tower entrance at u=-15.5, east addition to u=10.8), v NNW across main block v[-9.0,16.6].

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 9.5 m / total 13.5 m. Eave 9.5 m, ridge 11.8 m, total 13.5 m at bell tower, from three-story form; no Overture height. Inference flagged.
Gaps/inference: pilasters/relief panels simplified to bands; rafter extensions omitted.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: west bell tower rebuilt full-height with steep cap, entrance arch and belfry arches on three faces; third-level arched windows with pilasters and relief bands; east addition parapeted and fenestrated instead of blank cube; French tile roof/stucco. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

1936 east addition demoted to 6.0 m, plainer parapet, smaller windows split from the original east-end fenestration; original block and bell-tower cap raised slightly; stucco lightened. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 88001548 Goddard Hall

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/88001548-sheet.jpg, 88001548-render.png) and compared with nomination Section 7 text (cache-nm6/88001548-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/88001548-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2.5/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: West bell-tower entrance reduced to stub; third-level arched windows/pilasters clustered, east addition as blank cube.
footprintProblem: merged

## Evidence critique
Hipped French tile roof and stucco read, identity exact-name. Relief panels/rafter extensions simplified, L-outline merges 1936 addition.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
West bell tower full-height with steep cap, entrance and belfry arches, third-level arched windows/pilasters, east addition parapeted/fenestrated, French tile roof; L-outline merges 1936 addition. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Merged 1936 east addition in L-outline.
footprintProblem: merged

## Re-judge (stage 6)
East addition demoted/plainer with smaller windows, original block/bell-tower cap raised, stucco lightened, entrance/belfry arches and third-level arched windows/pilasters present. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Broad shallow French-tile hip dominates; merged 1936 east addition in L-outline.
footprintProblem: merged
