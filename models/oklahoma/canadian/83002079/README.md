---
nrhp_ref: '83002079'
name: West Point Christian Church
state: oklahoma
county: canadian
city: Yukon
address: SW of Yukon
gers_id: 010283bc-a5a2-4336-a403-d1e73f59ad36
overture_version: 2
status: finished
held_reason: null
lon: -97.79502439
lat: 35.44935281
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002079
sculpt: sculpt.py
anchor:
  lon: -97.79502439
  lat: 35.44935281
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a5f5b704e07258c0a741d13c80b94140b1ff95f0df7258c06226f67585b941404b4bf619e17258c086a0b48185b94140daeed412e17258c05c77f35487b94140fdd2eccbe37258c08b29a27087b9414056ed3fd7e37258c03965c97784b94140b6717acde17258c0456fa76384b94140f849ffdce17258c071b8454f80b94140a5f5b704e07258c0a741d13c80b94140
  bbox:
  - -97.7951563
  - 35.449226
  - -97.7949182
  - 35.4494458
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002079 — West Point Christian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. West Point Christian Church: white lap-siding frame church on native stone, steep gable, entry bell tower with fish-scale shingles, pyramidal bell-cast spire + cross, pointed-arch windows, rear addition. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `010283bc-a5a2-4336-a403-d1e73f59ad36` v2, score 35.6, dist 4.4 m, area 316.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 35.6 dist4.4 area316.6 incl addition, margin 16.6; identity confident. Anchor = footprint ring vertex-mean (-97.79502439, 35.44935281), never the NRHP point [-97.79487083299995, 35.449363496000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.5×14.1 m block on footprint PCA axes (u at -56.7°), gable_v roof, 1 storey(s).
2. Openings: 3 front bays, 4 side bays per floor, gothic openings per evidence/photo rhythm.
3. Features/materials: spire, cross_front, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 5.2 m / total 8.6 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint includes rear addition") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002079 West Point Christian Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint includes rear addition
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. West Point Christian Church: white lap-siding frame church on native stone, steep gable, entry bell tower with fish-scale shingles, pyramidal bell-cast spire + cross, pointed-arch windows, rear addition. Model: 1. Massing: footprint-rooted 22.5×14.1 m block on footprint PCA axes (u at -56.7°), gable_v roof, 1 storey(s). 2. Openings: 3 front bays, 4 side bays per floor, gothic openings per evidence/photo rhythm. 3. Features/materials: spire, cross_front, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: score 35.6, dist 4.4 m, area 316.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 35.6 dist4.4 area316.6 incl addition, margin 16.6; identity confident. Anchor = footprint ring vertex-mean (-97.79502439, 35.44935281), never the NRHP point [-97.79487083299995, 35.449363496000046]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: footprint includes rear addition
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
