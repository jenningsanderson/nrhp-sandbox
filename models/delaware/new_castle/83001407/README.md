---
nrhp_ref: '83001407'
name: Wesley M.E. Church
state: delaware
county: new_castle
city: McClellandville
address: DE 896
gers_id: 310776cb-7634-46f8-929b-d95063e21bdf
overture_version: 2
status: finished
lon: -75.7787826
lat: 39.7116148
eave_height_m: 4.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001407
anchor:
  lon: -75.7787826
  lat: 39.7116148
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ddedd6fd9f152c0785cf9d115db43402002b3e7d7f152c01a18795913db434063fa14b6d5f152c006fd3b9116db4340b0d63f3ed7f152c06441bc0919db43406ddedd6fd9f152c0785cf9d115db4340
  bbox:
  - -75.7788963
  - 39.711528
  - -75.7786689
  - 39.7117016
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001407 — Wesley M.E. Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text N-6758: 'frame, one story, gable-roofed Greek Revival... one bay by three bay gable front'; decorative gable shingles, gabled vestibule, shed wings, rear apse. Photo p.1 confirms all, white weatherboard.

## Match decision

Top candidate exact name; rectangle footprint = main+vestibule/shed wings+apse merged, subdivided per text/photo.
Chosen GERS 310776cb-7634-46f8-929b-d95063e21bdf v2, score 52.1, dist 12.9 m,
area 184.5 m2, Overture height 5.483424663543701, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Wesley M. E. Church', evidence ['dist 12.9m', "name-sim 1.00 'Wesley M. E. Church'"].
NRHP point [-75.77882047899999, 39.71180909800006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7787826, 39.7116148), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

White weatherboard gable-front church, centre vestibule with flanking shed wings NE, rear apse SW, dentil cornice, corner pilasters.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/pilasters/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.8 m, total 8.4 m. One-story gable-front church: eave 4.8 m, ridge 8.4 m from Photo p.1 proportions; Overture height 5.48 m is eave scale, not ridge.
Uncertainties: Internal subdivision of merged rectangle inferred from Photo p.1 proportions; apse wing form approximate.

Stage 5 (fix, NF24): judge's largest discrepancy addressed — decorative
patterned shingles now differentiated from plain weatherboard on the facade
gable and the mirroring vestibule gable (Photo p.1): alternating square-shingle
courses and pointed/fishscale rows in the warmer trim palette as relief
geometry clipped to each gable triangle, facade face only (rear gable plain).
Shingles are white-painted like the weatherboard in the photo, so palette
contrast is deliberately slight; differentiation is pattern + relief.
No massing/opening/silhouette change (regression check: side 2/2 sash rhythm
and gable outline unchanged in facade render). candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 83001407 Wesley M.E. Church (NJ23, separate critical judge)

Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Decorative patterned shingles in the facade (and vestibule) gable — a named identity feature — are not differentiated from plain weatherboard.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: One-story gable-front Greek Revival massing with centre gabled vestibule, flanking shed wings, rear apse plus small wing, double doors with large transom, shed-wing windows and three tall 2/2 side sash per side match Text/Photo p.1 well; cornice band and corner pilasters are present but dentil frieze is absent. Materials: WALL palette [0.88,0.86,0.80] weatherboard texture (embedded texture mean RGB 225,219,207; wall has baseColorTexture, no baseColorFactor — renderer default disregarded) gives the white weatherboard, roof baseColorFactor [0.45,0.40,0.34] wood-shingle brown-grey, trim [0.88,0.83,0.72], accent [0.16,0.20,0.24]; gable shingles share the wall texture/color. Footprint is a merged rectangle subdivided per text/photo proportions, which fits but is inferred internally.
Identity: Confirmed — exact name 'Wesley M. E. Church' and vestibule/shed-wing/gable-front form match. Side-bay regularity is correct; silhouette is right apart from undifferentiated gable shingling.

## Re-judge — stage 5 (NR18, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Dentil frieze is still only a plain cornice band, and the internal subdivision of the merged rectangle footprint is inferred.
footprintProblem: merged
Justification: Photo p.1 (cache-NC24) + stage-5 render viewed; candidate == rounds/stage-5.gltf. Stage-5 fix verified in code: facade and vestibule gables now carry alternating square-shingle courses and pointed/fishscale relief rows clipped to the gable triangles, differentiated from plain weatherboard by pattern/relief with deliberately slight palette contrast (white-painted in photo); rear gable plain. No regression: side 2/2 sash rhythm, vestibule/shed wings, apse and gable silhouette unchanged. Materials palette: wall textured white weatherboard (baseColorFactor null, texture mean RGB 225,219,207), roof [0.45,0.40,0.34] wood-shingle brown-grey, trim [0.88,0.83,0.72] shingle relief/cornice/pilasters, accent [0.16,0.20,0.24]. Identity confirmed (exact name 'Wesley M. E. Church').
