---
nrhp_ref: '91000311'
name: Severs Block
state: oklahoma
county: okmulgee
city: Okmulgee
address: 101 E. 6th St.
gers_id: 4fa8f0a7-f6c8-403a-a268-b72267688a27
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.97136945
lat: 35.62346975
eave_height_m: 8.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000311
sculpt: sculpt.py
anchor:
  lon: -95.97136945
  lat: 35.62346975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006d1ff2962bfe57c094cf3ccad2cf414067310cb32bfe57c0933655f7c8cf414044eb973e2afe57c0047c6decc8cf41404ad97d222afe57c0051555bfd2cf41406d1ff2962bfe57c094cf3ccad2cf4140
  bbox:
  - -95.9714172
  - 35.6233192
  - -95.9713217
  - 35.6236203
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000311 — Severs Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1904-07 Severs Block: 2-storey flat-roof salmon brick incorporating 1882 sandstone Romanesque store as W wall, canted corner entry with squat columns + brick arch + BANK, storefronts, 1/1 upper windows between pilasters, 3 cast-stone beltcourses, pedimented SEVERS BLOCK nameplate parapet. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `4fa8f0a7-f6c8-403a-a268-b72267688a27` v1, score 90.0, dist 0.0 m, area 266.4 m², sources ['OpenStreetMap'].
score 90 point-in area266.4 = segment of long block, footprint too-small/partial; neighbours 3-5m are adjoining segments. Anchor = footprint ring vertex-mean (-95.97136945, 35.62346975), never the NRHP point [-95.97136030399997, 35.62345156200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.1×8.0 m block on footprint PCA axes (u at 89.0°), flat roof, 2 storey(s).
2. Openings: 6 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: storefront, sign_band, band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 8.0 m / total 8.8 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; entry steps at central door. Addresses judge's largest discrepancy ("footprint too-small: footprint partial segment of block") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 91000311 Severs Block
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint too-small: footprint partial segment of block
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1904-07 Severs Block: 2-storey flat-roof salmon brick incorporating 1882 sandstone Romanesque store as W wall, canted corner entry with squat columns + brick arch + BANK, storefronts, 1/1 upper windows between pilasters, 3 cast-stone beltcourses, pedimented SEVERS BLOCK nameplate parapet. Model: 1. Massing: footprint-rooted 33.1×8.0 m block on footprint PCA axes (u at 89.0°), flat roof, 2 storey(s). 2. Openings: 6 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: storefront, sign_band, band; wall/roof/accent palette from evidence; lettering not modelled. Match: score 90.0, dist 0.0 m, area 266.4 m², sources ['OpenStreetMap']. score 90 point-in area266.4 = segment of long block, footprint too-small/partial; neighbours 3-5m are adjoining segments. Anchor = footprint ring vertex-mean (-95.97136945, 35.62346975), never the NRHP point [-95.97136030399997, 35.62 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-small: footprint partial segment of block
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
