---
nrhp_ref: '84002927'
name: Adair County Courthouse
state: oklahoma
county: adair
city: Stilwell
address: Division St.
gers_id: 7a3e4c02-3651-4807-909e-277477cfda87
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.62918156
lat: 35.81424867
eave_height_m: 10.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002927.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002927.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002927
sculpt: sculpt.py
anchor:
  lon: -94.62918156
  lat: 35.81424867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004113bc7c46a857c09029c4c837e84140207af76c42a857c0f6f46cb136e84140eaab504942a857c066063b0f38e841401abdbfe641a857c060d339f537e84140cd391d6d41a857c088403f9d3ce84140593e816646a857c0bd9580f33de841405fe4afda46a857c0364e548039e84140c467a15346a857c0a1606b5b39e841404113bc7c46a857c09029c4c837e84140
  bbox:
  - -94.6293246
  - 35.8141691
  - -94.6289933
  - 35.8143906
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002927 — Adair County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo viewed (front, 1983): 1929 three-story approx-rectangular buff brick courthouse with basement, carved stone detailing (curlicues/rosettes/high-relief Indian chief faces in headdress on door frames + parapet), square glass brick upper 3/4 of windows, frieze inscribed Adair County Courthouse with carved Indian heads above, modern metal-framed glass doors/windows, front central portion projects ~2ft, transitional/Art Deco. Photo: tall 2-story upper windows 7 bays + smaller basement/ground windows, raised entry steps.

## Match decision

Chosen GERS `7a3e4c02-3651-4807-909e-277477cfda87` v1, score 53.4, dist 11.6 m,
area 546.4 m², sources OpenStreetMap. named OSM candidate score 53.4 dist 11.6m name-sim 1.00 chosen over nearer ML fragment (39.6, 0.4m, 241m2, rejected too small/fragment); 28.6x22.0m, margin 13.8.
Anchor = footprint ring vertex-mean (-94.62918156, 35.81424867), never the NRHP point
(-94.62887564599998, 35.814287458000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -6°,
   u -12.9..15.7 m, v -7.5..14.5 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): pale glass-brick upper lights front/sides, frieze rosettes, carved panels flanking door, inscription panel. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 10.6 m / total 11.6 m from nomination form and photo
proportion. Palette WALL [0.72, 0.58, 0.42, 1] / ROOF [0.45, 0.43, 0.4, 1] / ACCENT [0.85, 0.8, 0.7, 1],
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84002927 Adair County Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: front orientation assumed; carved stone curlicues/rosettes/chief faces, inscribed frieze and glass-brick window upper lights absent, bays sparse.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story buff brick block, projecting center, raised entry and tall upper windows approximated; named footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: flat parapet correct; windows regular but sparse; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3.5/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: front orientation assumed unchanged; glass-brick lights/rosettes/carved panels now present.
footprintProblem: none
