---
nrhp_ref: '98001589'
name: Okmulgee Armory
state: oklahoma
county: okmulgee
city: Okmulgee
address: Jct. of 2nd. and Alabama Sts.
gers_id: 51389ab6-58a4-4a83-8746-6aaa6e5cc16a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.97679728
lat: 35.62716315
eave_height_m: 6.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001589
sculpt: sculpt.py
anchor:
  lon: -95.97679728
  lat: 35.62716315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000000451b3680fe57c009ee51c94ad041407c1bac4981fe57c0c82cd6cb4ad04140cafd0e4581fe57c0664007a74fd041408cfe2b8686fe57c01f7a9cb34fd0414074bc5d8a86fe57c0ec7882b34ad041406853bf1c87fe57c0803859b44ad041400e50752387fe57c0908e610443d04140097c348b86fe57c0670fb40243d04140f139668f86fe57c0222ddf443ed0414065f0e65f81fe57c0feb220393ed041407c32b55b81fe57c0d221cbdd42d0414071a13c3d80fe57c013e346db42d0414000451b3680fe57c009ee51c94ad04140
  bbox:
  - -95.9769982
  - 35.6268989
  - -95.9765754
  - 35.6274323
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

# 98001589 — Okmulgee Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed. 1937 WPA Okmulgee Armory: 1-storey limestone 210x147ft, central barrel-roof drill hall 85x125ft, flat-roof wings, square-topped towers/piers, tall vertical metal windows, stepped parapet entry, flagpole, chimney. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `51389ab6-58a4-4a83-8746-6aaa6e5cc16a` v4, score 90.0, dist 0.0 m, area 1940.9 m², sources ['Microsoft ML Buildings'].
score 90 point-in area1940.9 vs documented 2870m2, footprint partial/too-small. Anchor = footprint ring vertex-mean (-95.97679728, 35.62716315), never the NRHP point [-95.97668377799994, 35.62710539700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 54.7×35.5 m block on footprint PCA axes (u at 89.4°), hip roof, 1 storey(s).
2. Openings: 9 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: towers_twin, sign_band, flagpole, chimney1, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 6.5 m / total 9.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front. Addresses judge's largest discrepancy ("footprint too-small: footprint smaller than documented plan") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 98001589 Okmulgee Armory
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint too-small: footprint smaller than documented plan
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed. 1937 WPA Okmulgee Armory: 1-storey limestone 210x147ft, central barrel-roof drill hall 85x125ft, flat-roof wings, square-topped towers/piers, tall vertical metal windows, stepped parapet entry, flagpole, chimney. Model: 1. Massing: footprint-rooted 54.7×35.5 m block on footprint PCA axes (u at 89.4°), hip roof, 1 storey(s). 2. Openings: 9 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: towers_twin, sign_band, flagpole, chimney1, steps; wall/roof/accent palette from evidence; lettering Match: score 90.0, dist 0.0 m, area 1940.9 m², sources ['Microsoft ML Buildings']. score 90 point-in area1940.9 vs documented 2870m2, footprint partial/too-small. Anchor = footprint ring vertex-mean (-95.97679728, 35.62716315), never the NRHP point [-95.97668377799994, 35.62710539700004]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-small: footprint smaller than documented plan
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
