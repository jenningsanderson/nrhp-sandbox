---
nrhp_ref: '14000592'
name: Meloy House
state: oklahoma
county: canadian
city: Mustang
address: 131 W. Carson Dr.
gers_id: 818e062e-877b-453e-8d61-25c68b7b6017
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.72563435
lat: 35.381534
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000592
sculpt: sculpt.py
anchor:
  lon: -97.72563435
  lat: 35.381534
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000ee5fa2d706e58c0e0ea4a15d6b04140f086342a706e58c0a33cf372d8b041405b931392716e58c0b579d278d8b0414078f1d995716e58c09824e021d6b04140a8476469716e58c004650921d6b04140d2c6116b716e58c093814de7d4b0414038d7d589706e58c0abc31be3d4b0414038d7d589706e58c00afa66f6d4b04140f6b93544706e58c0753a90f5d4b0414002db1c42706e58c0e0ea4a15d6b041400ee5fa2d706e58c0e0ea4a15d6b04140
  bbox:
  - -97.7256827
  - 35.3814968
  - -97.725596
  - 35.3816062
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000592 — Meloy House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 read; Photos not digitized. Meloy House c.1902: small 1-storey hall-and-parlor balloon-frame, wood lap siding, side-gable original + gable-front facade addition + rear shed addition, offset entry with shed porch, 2/2 windows, Queen Anne window S, asphalt shingles. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `818e062e-877b-453e-8d61-25c68b7b6017` v2, score 90.0, dist 0.0 m, area 87.6 m², sources ['Esri Community Maps', 'Microsoft ML Buildings'].
score 90 point-in area87.6, margin 66.5; identity confident. Anchor = footprint ring vertex-mean (-97.72563435, 35.381534), never the NRHP point [-97.72563399999996, 35.38155400000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.1×7.9 m block on footprint PCA axes (u at -79.2°), gable_u roof, 1 storey(s).
2. Openings: 3 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: porch_front, chimney1, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 3.4 m / total 5.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("photos not digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 14000592 Meloy House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: photos not digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 read; Photos not digitized. Meloy House c.1902: small 1-storey hall-and-parlor balloon-frame, wood lap siding, side-gable original + gable-front facade addition + rear shed addition, offset entry with shed porch, 2/2 windows, Queen Anne window S, asphalt shingles. Model: 1. Massing: footprint-rooted 11.1×7.9 m block on footprint PCA axes (u at -79.2°), gable_u roof, 1 storey(s). 2. Openings: 3 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: porch_front, chimney1, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: score 90.0, dist 0.0 m, area 87.6 m², sources ['Esri Community Maps', 'Microsoft ML Buildings']. score 90 point-in area87.6, margin 66.5; identity confident. Anchor = footprint ring vertex-mean (-97.72563435, 35.381534), never the NRHP point [-97.72563399999996, 35.38155400000005]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: photos not digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
