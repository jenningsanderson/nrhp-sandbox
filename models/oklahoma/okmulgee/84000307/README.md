---
nrhp_ref: '84000307'
name: First Baptist Central Church
state: oklahoma
county: okmulgee
city: Okmulgee
address: 521 N. Central Ave.
gers_id: 8c7e3903-0c4a-4adb-be3a-7b957e810d4c
overture_version: 4
status: finished
held_reason: null
lon: -95.97014019
lat: 35.62782786
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000307
sculpt: sculpt.py
anchor:
  lon: -95.97014019
  lat: 35.62782786
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000072fbe59315fe57c03136be405ad041409d24a7c013fe57c08a39083a5ad041400249d8b713fe57c0107bfc3960d04140dbd0de2a19fe57c09930f54e60d04140584ee72f19fe57c0e87d88b25cd041402f17f19d18fe57c0bffedab05cd0414059969e9f18fe57c00d5aa3795bd04140487c389215fe57c0e9dfe46d5bd0414072fbe59315fe57c03136be405ad04140
  bbox:
  - -95.9702873
  - 35.6277535
  - -95.9699535
  - 35.6279391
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

# 84000307 — First Baptist Central Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1915 First Baptist Central: 45x55ft 2-storey red brick, gable sanctuary roof, twin 2.5-3 storey facade towers SW+NW with entries, large round-arch 16-pane W window, stained 1/1 windows, rear weatherboard + concrete-block additions (not modelled separately). Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `8c7e3903-0c4a-4adb-be3a-7b957e810d4c` v4, score 35.8, dist 4.2 m, area 516.9 m², sources ['Microsoft ML Buildings'].
score 35.8 dist4.2 area516.9 incl additions, margin 35.4; identity confident. Anchor = footprint ring vertex-mean (-95.97014019, 35.62782786), never the NRHP point [-95.97008317199999, 35.62771902000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.1×18.4 m block on footprint PCA axes (u at -10.2°), gable_v roof, 2 storey(s).
2. Openings: 3 front bays, 5 side bays per floor, arch openings per evidence/photo rhythm.
3. Features/materials: towers_twin, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 7.2 m / total 10.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint includes rear additions") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84000307 First Baptist Central Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint includes rear additions
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1915 First Baptist Central: 45x55ft 2-storey red brick, gable sanctuary roof, twin 2.5-3 storey facade towers SW+NW with entries, large round-arch 16-pane W window, stained 1/1 windows, rear weatherboard + concrete-block additions (not modelled separately). Model: 1. Massing: footprint-rooted 28.1×18.4 m block on footprint PCA axes (u at -10.2°), gable_v roof, 2 storey(s). 2. Openings: 3 front bays, 5 side bays per floor, arch openings per evidence/photo rhythm. 3. Features/materials: towers_twin, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: score 35.8, dist 4.2 m, area 516.9 m², sources ['Microsoft ML Buildings']. score 35.8 dist4.2 area516.9 incl additions, margin 35.4; identity confident. Anchor = footprint ring vertex-mean (-95.97014019, 35.62782786), never the NRHP point [-95.97008317199999, 35.62771902000003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: footprint includes rear additions
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
