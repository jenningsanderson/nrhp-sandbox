---
nrhp_ref: '04000521'
name: McDougal Filling Station
state: oklahoma
county: craig
city: Vinita
address: 443956 E. OK 60
gers_id: b99e49ff-db67-4e96-8b74-df5b410e2829
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 8.2m, score 31.8 below 34;
  awaiting independent judge'
lon: -95.08958157
lat: 36.62720807
eave_height_m: 3.1
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000521
sculpt: sculpt.py
anchor:
  lon: -95.08958157
  lat: 36.62720807
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065e3c116bbc557c076b0b44247504240befd1422bbc557c00a50ae844950424034e6bf51bcc557c040d9397249504240a62bd846bcc557c041f916314750424065e3c116bbc557c076b0b44247504240
  bbox:
  - -95.0896191
  - 36.6271726
  - -95.089544
  - 36.6272436
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 8.2m, score 31.8
    below 34; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000521 — McDougal Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): alternating light/dark Ozark Giraffe rubble patches, rafter-tail brackets, wide stone lintel, west plate window moved near front with surround/dark glass, chimney bands (identity held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

1941 house-type filling station, Ozark Giraffe sandstone veneer (light/dark rubble), front-gable red asphalt roof, exposed rafter tails, south front door west + large double-hung window east under wide stone lintel, large plate window west side near front, casements east side, small north window, stone chimney. Photos 1-2 viewed (south front, north rear).

## Match decision

Chosen b99e49ff score31.8 dist8.2m area49.3m2 margin13.7 over 140.6m2 neighbour 21.9m; 6.8x7.8m fits small house-type station and hugs north side of OK-60/Route 66 as described; assumptive identity_held.
Chosen GERS `b99e49ff-db67-4e96-8b74-df5b410e2829` v1, score 31.8, dist 8.2 m,
area 49.3 m², Overture height None, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-95.08958157, 36.62720807), never the NRHP point
(-95.08966820799998, 36.627303966000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -3.4..3.4 m at 0°, v -3.9..3.9 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): alternating light/dark Ozark Giraffe rubble patches, rafter-tail brackets, wide stone lintel, west plate window moved near front with surround/dark glass, chimney bands (identity held unchanged).

Heights eave 3.1 m / total 5.2 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 04000521 McDougal Filling Station
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity remains assumptive (score 31.8, 8.2 m) and Ozark Giraffe rubble/stone lintel/rafter tails read as plain tan walls in render.
footprintProblem: none
Critique: Front-gable house-type massing, red roof, chimney and side windows match photos; south door+large window under stone lintel and west plate window are weak/absent in the rendered elevation, stone veneer undifferentiated.
Regression/detail check: Openings regular, no spurious dormers/spire/signage; chimney documented.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: assumptive identity unchanged; Ozark Giraffe rubble/lintel/rafter tails now differentiated.
footprintProblem: none
