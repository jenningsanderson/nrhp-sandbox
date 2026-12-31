---
nrhp_ref: '03000735'
name: Phillips Chapel CME Church
state: new-mexico
county: dona_ana
city: Las Cruces
address: 638 N. Tornillo St.
gers_id: 8509d75a-7f8b-4953-b03b-8c3a1953a925
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.7744837
lat: 32.31553015
eave_height_m: 3.4
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000735
sculpt: sculpt.py
anchor:
  lon: -106.7744837
  lat: 32.31553015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000085163e792b15ac062f71dc3632840400ee3248392b15ac033654c66612840405d13776190b15ac051ee8854622840406fdd280d90b15ac0ebf4cd4763284040c209963490b15ac0c1b79f4264284040d4febdca90b15ac0267d10b864284040085163e792b15ac062f71dc363284040
  bbox:
  - -106.7745913
  - 32.3154724
  - -106.7744172
  - 32.3155737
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

# 03000735 — Phillips Chapel CME Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (front/rear/north elevations). 1912 one-story adobe vernacular church, 29x38 ft nave plus 8 ft hexagonal rear apse, buttresses flanking the west front facade, pedimented board-and-batten gable, medium-pitch asphalt shingle roof, open eaves, two-leaf entry flanked by narrow 2/2 windows, three side windows, small apse windows, 2001 southeast addition.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

REASSIGNED from nearest candidate: top candidate a3573aaa (score 36.3, 3.7 m, 72.0 m2) and 252.3 m2 neighbour rejected as wrong buildings; chosen 5th candidate is Overture-named 'Phillips Chapel Christian Methodist Episcopal Church', religious/church, 119.1 m2, 32.3 m north of NRHP point, outline with tapered east apse matching 29x38 ft + apse dimensions. Name+form+size evidence outweighs distance.
Chosen primary GERS `8509d75a-7f8b-4953-b03b-8c3a1953a925` v2, area 119.1 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.77448370, 32.31553015), never the NRHP point (-106.77428051599998, 32.315218833000074).

Identity concerns: strong by Overture name, church class and apse outline; distance from NRHP point (32.3 m) flagged.

Footprint problem: none major; 2001 southeast addition is merged into the straight south outline and not modelled as a separate mass.

## Model / stages / palette / heights

Frame: u along nave axis at 14.4deg (west front at u=-9.4, apse east to u=6.1), v across 8.4 m width.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 3.4 m / total 5.2 m. Eave 3.4 m/total 5.2 m from one-story form, 11 ft interior ceiling in nomination and photo proportion; Overture height 2.71 m rejected as ML underestimate.
Gaps/inference: southeast addition merged in outline; cross plaque simplified to a slab, symbol not modelled.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: stepped buttresses flanking west front; pedimented board-and-batten gable with battens and cross; hexagonal apse with six-segment roof instead of distorted flat cap; adobe walls, medium-pitch roof kept at proper scale. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Roof lowered to medium pitch (total 5.35 m), tight eaves and lightened asphalt shingles so it no longer reads oversized/dark; apse roof, pediment and cross lowered with it. The 2001 addition is not in the footprint outline, so none was invented. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — dona_ana 03000735 Phillips Chapel CME Church

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/03000735-sheet.jpg, 03000735-render.png) and compared with nomination Section 7 text (cache-nm6/03000735-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/03000735-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2.5/2/3/3.5 = 2.80
Verdict: HELD
Largest discrepancy: Buttresses flanking west front and pedimented board-and-batten gable absent; oversized black roof and distorted hexagonal apse.
footprintProblem: merged

## Evidence critique
Identity strong by Overture church name and apse outline 32m north of point. Side windows irregular, 2001 addition merged into south outline.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Stepped buttresses flank west front, pedimented board-and-batten gable with cross, hexagonal apse with segmented roof; roof still oversized/dark vs photos, 2001 addition merged south. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Oversized dark roof; south addition merged into outline.
footprintProblem: merged

## Re-judge (stage 6)
Medium-pitch roof, stepped buttresses, pedimented board-and-batten gable with cross and hexagonal apse match photos; no invented 2001 addition. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Roof still oversized/dark vs photos despite lowering/lightening.
footprintProblem: merged
