---
nrhp_ref: '06001250'
name: El Raton Theater
state: new-mexico
county: colfax
city: Raton
address: 115 N. Second St.
gers_id: eda1bba6-9679-42b3-857a-4b5bd10132ca
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.4390644
lat: 36.90264337
eave_height_m: 9.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001250
sculpt: sculpt.py
anchor:
  lon: -104.4390644
  lat: 36.90264337
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000068debb171c5ac08f368e588b73424092cd55f31c1c5ac00b24287e8c7342401b834e081d1c5ac0a83c15cb88734240800640811c1c5ac08594449b887342408ac7eafb151c5ac00e2263ff8673424007bbbc94151c5ac0cb0cc0ab8a7342400068debb171c5ac08f368e588b734240
  bbox:
  - -104.439272
  - 36.9025573
  - -104.4388172
  - 36.902725
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001250 — El Raton Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix awaiting re-judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (facade and entry detail). 1930 two-story brick Late Gothic Revival 'Medieval Spanish castle' theatre, symmetrical facade with crenellated parapet flanked by small towers, blind arcades, brackets, oriels, polychromatic tan/brown/blonde brick with white concrete trim, paired casements above, marquee and vertical El Raton neon sign, recessed entry with ticket booth, two commercial spaces flanking, flat roof at front/rear and gambrel roof over auditorium, red brick side walls.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

REASSIGNED: nearest/top candidate 9c194697 'R&D Honda' (score 31.9, 8.1 m, 246.5 m2) rejected as the wrong building; chosen candidate is Overture-named 'El Raton Theatre' (name-sim 0.94, 527.4 m2, 40.5x13.1 m theatre plan) 157.1 m from the NRHP point, which is offset north along Second St.
Chosen primary GERS `eda1bba6-9679-42b3-857a-4b5bd10132ca` v1, area 527.4 m²,
sources ['OpenStreetMap']. Anchor = primary footprint ring vertex-mean
(-104.43906440, 36.90264337), never the NRHP point (-104.43976183899997, 36.90421636800005).

Identity concerns: strong by Overture name and theatre plan despite 157.1 m point offset; facade-end (west) reading from street address/photos.

Footprint problem: west facade end of outline is slanted/notched; facade modelled at u=-18.5 inside the outline extents.

## Model / stages / palette / heights

Frame: u along auditorium axis at -8.7deg (west facade at u=-18.5, auditorium east to u=21.3), v across 13.1 m facade width.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 9.0 m / total 11.0 m. Eave 9.0 m/total 11.0 m at facade towers/sign from two-story form and photo proportion; no Overture height. Inference flagged.
Gaps/inference: oriels/brackets/crenellation simplified; marquee and vertical sign are slabs, lettering not modelled; gambrel approximated by gable.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Stage 5 (fix round, awaiting re-judge)

Addressed the stage-4 judge's largest discrepancy: flat parapet front + gambrel auditorium roof replacing gable/hip; polychromatic tan-brown brick facade vs red-brick (accent) auditorium sides; twin towers with crenellated caps, blind-arcade Gothic slits and oriels; paired casements; projecting marquee and tall vertical sign blade with letter bands. Wall colour is now carried as glTF baseColorFactor with a light material texture (stage 3 rendered beige in texture-blind renderers). Footprint/anchor unchanged. Regression-checked against stage 3 (massing retained except where the judge flagged roof/feature form; openings regularised/grouped, none made irregular). No stage-5 scores claimed; verdict remains held pending independent re-judge.

## Stage 6 (second fix round, awaiting re-judge)

Removed the overlapping second row of Gothic slits that muddled the facade; paired casements enlarged and framed by white-concrete blind-arcade piers, oriels and commercial storefronts enlarged with transom bands, ticket booth recessed behind the facade plane, sign letter plates now on the sign face only (no wrapping stripes). Facade brick lightened to tan/blonde against red-brick auditorium sides. Every material (wall/roof/trim/accent) now carries an explicit glTF baseColorFactor in its evidence colour. Footprint/anchor/GERS unchanged. Candidate is `rounds/stage-6.gltf`. No stage-6 scores claimed; verdict remains held pending independent re-judge.

## Judge reviews

# Independent judge — colfax 06001250 El Raton Theater

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/06001250-sheet.jpg, 06001250-render.png) and compared with nomination Section 7 text (cache-nm6/06001250-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/06001250-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3/2.5/2/2/3.5 = 2.60
Verdict: HELD
Largest discrepancy: Ornate symmetrical Late Gothic facade (crenellated parapet, twin towers, blind arcades, oriels, polychromatic brick) flattened to plain beige wall with slab marquee/sign; gambrel auditorium roof read as plain gable/hip.
footprintProblem: none

## Evidence critique
Identity strong by Overture name 'El Raton Theatre' despite 157m NRHP-point offset. Side Gothic windows sparse/invented-looking; commercial flanks and recessed ticket booth not readable.
- Massing/roof 3: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 2.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 2: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 2: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3.5: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: not met.

## Re-judge (stage 5)
Own z-buffer renderer (texture x baseColorFactor, 4 azimuths) vs nomination photos/Sec.7: gambrel auditorium roof, red-brick sides, tan facade, twin crenellated towers, marquee and vertical sign now present; facade blind arcades/oriels read muddled at model scale and sign letter-bands stripe oddly. No regression beyond facade clutter. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re/render-*.jpg), vs cache-nm6 nomination contact sheets/text.
Re-judge scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Ornate Gothic facade detail still muddled/small vs photo; commercial flanks/recessed booth weak.
footprintProblem: none

## Re-judge (stage 6)
Cleaner facade: blind-arcade piers, paired casements, enlarged oriels/storefronts, recessed booth, sign plates on face only, tan facade vs red-brick gambrel auditorium, marquee/vertical sign. Candidate==stage-6 verified; own 4-azimuth texture x baseColorFactor render vs cache-nm6 photos. Renderer: own numpy/PIL z-buffer rasterizer, texture x baseColorFactor, 4 azimuths (judge-nm6-re2/render-*.jpg), vs cache-nm6/cache-nm6-fix/cache-nm6-fix2 nomination contact sheets/text.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Facade openings/towers still small and slit-like vs ornate photo facade; auditorium side slits sparse.
footprintProblem: none
