---
nrhp_ref: '96000263'
name: Raton Junior--Senior High School
state: new-mexico
county: colfax
city: Raton
address: 500 S. 3rd St.
gers_id: bb01b1b2-46f8-4916-a32c-db827e6cbec5
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.4423785
lat: 36.89765595
eave_height_m: 9.4
total_height_m: 11.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000263
sculpt: sculpt.py
anchor:
  lon: -104.4423785
  lat: 36.89765595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000028000000dcdd5e2d521c5ac0d27e5afbf1724240040c8112551c5ac0256310b3f27242400ab2af86551c5ac0ebb82b05ee72424063e30ba4551c5ac092b5e10bee724240f2e20ee5551c5ac0e144f46beb7242405105ed1f551c5ac0941d763aeb7242408dbedded551c5ac0d33fd2f1e2724240744b6194561c5ac050ebec1ae3724240fd2e6ccd561c5ac05710b9cfe0724240170d198f521c5ac022179cc1df72424065c16966521c5ac0d4450a65e17242400d54c6bf4f1c5ac0f8d96dbce0724240e9071ad84f1c5ac0b7d672c2df724240e34ae2514f1c5ac076e7e4a0df7242401f076f594f1c5ac01150864fdf7242408a308f464f1c5ac094d27d4adf724240b9556bbc4f1c5ac00d2f2d8fda724240e94c350e501c5ac001254fa3da724240f5b23742501c5ac03e2fcb8dd8724240c10aa6504c1c5ac0686cf992d77242409e62d5204c1c5ac01af78b7ed972424009162c7a4c1c5ac0cc2b3295d97242401523a69f4b1c5ac0fd063763e27242409e65715a4b1c5ac05d0f7052e2724240981b672e4b1c5ac03f24d7a8e2724240693ba6ee4a1c5ac037cbc05ce67242406e85b01a4b1c5ac001704793e6724240f80f33454a1c5ac0f760ad35ef724240395e81e8491c5ac0af6c301eef7242400479d1b2491c5ac090d78349f17242404fa84cd64d1c5ac08a141450f27242406d4b2e104e1c5ac0973ecffaef724240321c74ae4d1c5ac0bb8a7be2ef7242405b6a73524e1c5ac0e897d244e9724240ee06d15a511c5ac0a0b7c205ea72424095a76219511c5ac07ba75da7ec7242409bf16c45511c5ac00a6245b2ec724240e877abf8501c5ac00856d5cbef7242400ba7165b521c5ac014eae923f0724240dcdd5e2d521c5ac0d27e5afbf1724240
  bbox:
  - -104.442798
  - 36.8972038
  - -104.4419982
  - 36.8980316
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000263 — Raton Junior--Senior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (east facade, entry detail, rear manual-arts addition). 1939 PWA two-story Modernistic textured brick school, flat asphalt roof with parapet and concrete coping, stepped symmetrical facade with large recessed entry, modified H-plan, gym/auditorium rear centre, manual arts southwest and pool northwest at rear, large grouped 2/2 aluminium windows with red brick sills, side entries with wide stairs and concrete piers, main entry alcoves with stylized fluted concrete piers and terra-cotta panels, gym large grouped metal windows, 1970 music addition northwest.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Score 105, Overture name 'Raton Middle School', 3,658.9 m2 merged H-plan outline including gym/shops/pool/additions. Accepted with merged-outline flag.
Chosen primary GERS `bb01b1b2-46f8-4916-a32c-db827e6cbec5` v3, area 3658.9 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.44237850, 36.89765595), never the NRHP point (-104.44261640299999, 36.89757709700007).

Identity concerns: strong (score, renamed name).

Footprint problem: merged H-plan + gym + manual arts/pool/music additions in 39-point outline; modelled as east main block + central + west masses.

## Model / stages / palette / heights

Frame: u ESE at -8.9deg, v NNE along east facade; east front at u=27.8, rear gym/additions west to u=-34.7.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 8.6 m / total 9.4 m. Eave 8.6 m/total 9.4 m at parapet from two-story form/photos; Overture height 6.81 m flagged as low.
Gaps/inference: fluted piers/terra-cotta panels simplified to blocks/bands.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: one-story sloped masses replaced by two-story flat roofs behind parapets with stepped central facade bay; grouped windows both floors; large recessed entry with fluted piers and terra-cotta (accent) panels; textured brick. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Historic two-story block raised to 9.4 m (read low) with taller grouped windows both floors and stepped central bay to 11.0 m; gym/pool/music/manual-arts additions demoted to 5.6-6.8 m, plainer, smaller windows. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 96000263 Raton Junior--Senior High School

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/96000263-sheet.jpg, 96000263-render.png) and compared with nomination Section 7 text (cache-nm6/96000263-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/96000263-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 2.5/2.5/2/2/2.5 = 2.30
Verdict: HELD
Largest discrepancy: Two-story stepped symmetrical facade with large recessed entry, fluted piers and terra-cotta panels reads as one-story sloped-roof masses; grouped windows sparse.
footprintProblem: merged

## Evidence critique
Textured brick beige. Merged H-plan gym/manual-arts/pool/music additions dominate historic block.
- Massing/roof 2.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Two-story flat parapeted masses, stepped central bay, grouped windows both floors, recessed entry with piers/terra-cotta panels; still reads low and merged H-plan additions dominate. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Merged gym/pool/music additions dominate; reads low for two stories.
footprintProblem: merged

## Re-judge (stage 6)
Two-story historic block and stepped central bay raised with taller grouped windows both floors, additions demoted/plainer; flat merged additions still largest masses. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged gym/pool/music additions dominate H-plan.
footprintProblem: merged
