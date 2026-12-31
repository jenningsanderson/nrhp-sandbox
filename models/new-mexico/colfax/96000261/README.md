---
nrhp_ref: '96000261'
name: Columbian School
state: new-mexico
county: colfax
city: Raton
address: 700 N. 2nd St.
gers_id: 2863cef4-e7fa-430b-a6cf-601cb0aba82a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.43792378
lat: 36.90961783
eave_height_m: 5.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000261
sculpt: sculpt.py
anchor:
  lon: -104.43792378
  lat: 36.90961783
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000002f0b372a011c5ac08440d3b771744240cad2985a001c5ac0ed88f9a875744240511d6107041c5ac0f211e79777744240a48ee964041c5ac0d6743dd175744240ba4e7ee6071c5ac09309aea8777442402073afdd071c5ac0cff34cd477744240bf8c182c0b1c5ac08655bc9179744240ad3594da0b1c5ac029fdce4076744240d3687231061c5ac042791f477374424026ee6767071c5ac0ece9d9626d7442408a37d7d5091c5ac0aac601aa6e7442403048fab40a1c5ac0c4a4ae6b6a744240975ef646081c5ac006c8862469744240072ba96e091c5ac0f155e185637442405996f9580b1c5ac06d156987647442405f8143030c1c5ac09972744b617442401a434afd061c5ac0ff4355a75e74424033182312051c5ac0cb9b68fc67744240741eba45051c5ac0c4aae6de68744240c21ac28c041c5ac099a9ff626c744240dabb500a041c5ac0519bddff6c7442409f8f32e2021c5ac0fbcc599f727442402f0b372a011c5ac08440d3b771744240
  bbox:
  - -104.4382332
  - 36.9091386
  - -104.4375216
  - 36.90996
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000261 — Columbian School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (east entry facade, north facade addition). 1939 WPA one-story Moderne school, smooth brown brick, flat roof with concrete-capped parapets, recessed centre entry in slightly stepped facade facing N. 2nd St. (east), gym/auditorium behind centre, three classrooms each side marked by groups of five 1/1 windows with yellow-brown panel above and brick sills, recessed end entries, office spaces flanking entry with curved walls, four vertical windows and roofs stepped below main, square brick chimney north side of gym, 1950 southwest/northwest and 1970 northeast additions.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

REASSIGNED from same-release Overture dump: top matches candidate 191.6 m2 house (score 35.8, 4.2 m) rejected as far too small for six-classroom-plus-gym school, surrounding candidates are houses; chosen 2,283.5 m2 footprint centred about 75 m south of NRHP point is the school campus building. Coordinator: matches file missed this footprint.
Chosen primary GERS `2863cef4-e7fa-430b-a6cf-601cb0aba82a` v2, area 2283.5 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.43792378, 36.90961783), never the NRHP point (-104.43736149199998, 36.91008246900003).

Identity concerns: strong by size/plan as only school-scale footprint at address; dump reassignment flagged.

Footprint problem: merged historic block + gym + 1950/1970 additions in irregular outline; modelled as east block + gym + addition masses.

## Model / stages / palette / heights

Frame: u ESE at -18.3deg, v NNE along east facade; east front at u=16.4, gym behind centre west, additions north/southwest.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 5.0 m / total 6.8 m. Eave 5.0 m/total 6.8 m at gym/chimney from one-story form/photos; Overture height 5.06 m supports eave.
Gaps/inference: curved office walls approximated by boxes; yellow-brown panels as trim slabs.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: sloped slabs replaced by flat roofs behind concrete-capped parapets; six groups of five classroom windows with panels above; recessed stepped entry bay; curved office walls as cylinders flanking entry; smooth brown brick. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Historic block raised to 5.7 m, classroom banks taller, entry/curved office walls stepped up; 1950/1970 additions demoted to 3.6 m, plainer parapets, smaller/fewer windows. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 96000261 Columbian School

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/96000261-sheet.jpg, 96000261-render.png) and compared with nomination Section 7 text (cache-nm6/96000261-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/96000261-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2/2/2/2.5 = 2.30
Verdict: HELD
Largest discrepancy: Groups of five classroom windows, recessed stepped entry and curved office walls absent; flat roof as sloped slabs, smooth brown brick beige.
footprintProblem: merged

## Evidence critique
Identity strong by school scale/plan (matches file missed footprint). Merged 1950/1970 additions and gym dominate; openings singleton/irregular.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 2.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Flat parapeted roofs, groups of five classroom windows, recessed stepped entry, curved office walls, brown brick; merged additions/gym dominate and detail is small at footprint scale. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged 1950/1970 additions dominate historic block.
footprintProblem: merged

## Re-judge (stage 6)
Historic block raised, classroom banks taller, stepped entry/curved office walls clearer and additions demoted, but large flat merged masses remain dominant. Candidate==stage-6 verified. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged 1950/1970 additions dominate historic block.
footprintProblem: merged
