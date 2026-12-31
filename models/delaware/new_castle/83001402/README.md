---
nrhp_ref: '83001402'
name: Old Fort Church
state: delaware
county: new_castle
city: Christiana
address: Old Baltimore Pike
gers_id: e6487b0a-6828-4648-a690-a179bc087170
overture_version: 4
status: held
lon: -75.65921359000001
lat: 39.66784612
eave_height_m: 4.3
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001402
anchor:
  lon: -75.65921359000001
  lat: 39.66784612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ebdc596034ea52c02569ed6c7ed54340381be1a334ea52c04404d2b47ad5434059a5f44c2fea52c0dfb42ad379d543405f93da302fea52c0158035bd7ad54340adbdf49b2eea52c038cce1a47ad54340fa884e852eea52c014c2b4b97bd543406581c0142fea52c055b142db7bd543400c676d092fea52c0fcef77de7cd54340c3972e6931ea52c00d897b2c7dd54340b15a4f6331ea52c0667220da7dd54340ebdc596034ea52c02569ed6c7ed54340
  bbox:
  - -75.6594629
  - 39.6677803
  - -75.6590894
  - 39.6679207
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001402 — Old Fort Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text N-5276: 'one story, gable-roofed brick structure... three bay by three bay rectangular, gable front plan'; dark-green decorative shingle gables; modified lancet windows; facade vestibule + rear annex. Photo p.1 confirms offset vestibule and south lancets.

## Match decision

REASSIGNED from top ML candidate (separate building north) to named 'Old Fort Union African Methodist Episcopal Church' footprint: vestibule+main+annex plan matches text/photo.
Chosen GERS e6487b0a-6828-4648-a690-a179bc087170 v4, score 31.9, dist 8.1 m,
area 340.2 m2, Overture height 3.623533010482788, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Old Fort Union African Methodist Episcopal Church', evidence ['dist 8.1m'].
NRHP point [-75.65917224099996, 39.66795008500003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.65921359000001, 39.66784612), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

Brick gable-front main block, offset gabled vestibule east, wider lower rear annex west, shingled gables.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/pilasters/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.3 m, total 7.4 m. One-story gable-front church: eave 4.3 m, ridge 7.4 m from Photo p.1 proportions; Overture height 3.62 m is below eave scale, not total.
Uncertainties: Annex date/form not described beyond 'annex on the rear' — modelled from footprint width/height inferred; north openings mirror south.

Stage-5 fix (NF23): rear annex made subordinate — shrunk from
15.9x12.6 m / eave 3.6 m / ridge 6.0 m to 8.6x8.6 m / eave 2.9 m /
ridge 4.7 m (narrower and well below 7.4 m church ridge), annex sash
reduced to two regular windows per side, plinths refitted to main/annex.
Merged-footprint remainder west/north is not asserted as annex.
candidate.gltf = rounds/stage-5.gltf (cmp verified), render viewed:
church now dominates, lancet regularity unchanged.

## Judge reviews

# Judge — 83001402 Old Fort Church (NJ23, separate critical judge)

Final scores: 2.5/3.0/3.0/3.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Rear annex is modelled longer, wider and nearly as tall as the church, dominating the silhouette on unverified subdivision of a merged footprint.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Gable-front brick church, offset facade vestibule, dark-green shingled gables, mitred-arch gable window and three modified-lancet (sash + triangular transom) windows per side match Text/Photo p.1. But the annex (15.9 m vs 12.5 m main block, ridge 6.0 m vs 7.4 m) with invented regular sash and intersecting roofs overwhelms the 3x3-bay church, and decorative shingle patterning is flat color only. Materials: WALL palette [0.52,0.30,0.24] brick texture (embedded texture mean RGB 127,73,60; wall has baseColorTexture, no baseColorFactor — renderer pale walls disregarded), accent baseColorFactor [0.16,0.28,0.22] correctly dark green for gables, roof [0.30,0.32,0.30], trim [0.88,0.83,0.72].
Identity: Church front confirmed by named footprint 'Old Fort Union African Methodist Episcopal Church', offset vestibule and lancets; annex extent/date within the merged footprint is uncertain, hence footprint fit held. Lancet regularity is good; annex windows are regular but unevidenced.

## Re-judge — stage 5 (NR18, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Rear annex extent remains an unverified subdivision of the merged footprint, with the merged remainder west/north now simply dropped.
footprintProblem: merged
Justification: Photo p.1 (cache-NC24) + stage-5 render viewed; candidate == rounds/stage-5.gltf. Stage-5 fix verified: annex shrunk to 8.6x8.6 m, eave 2.9/ridge 4.7 m, subordinate to the 7.4 m church, sash reduced to two regular per side; church now dominates and lancet regularity is unchanged (no regression). Held: annex form/date still unevidenced beyond 'annex on the rear', decorative shingle patterning is flat dark-green color only. Materials palette: wall textured brick (baseColorFactor null, texture mean RGB 127,73,60), accent [0.16,0.28,0.22] dark-green shingled gables, roof [0.30,0.32,0.30], trim [0.88,0.83,0.72]. Identity confirmed for the church front (named Old Fort Union AME footprint, offset vestibule, lancets).
