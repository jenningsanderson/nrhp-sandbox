---
nrhp_ref: '82003670'
name: Mulvey Mercantile
state: oklahoma
county: canadian
city: Yukon
address: 425 W. Main
gers_id: 45d44de6-3dd9-4eaa-94d1-b78ffcb4d7ed
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, footprint partial
lon: -97.7438189
lat: 35.50343225
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003670
sculpt: sculpt.py
anchor:
  lon: -97.7438189
  lat: 35.50343225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e62a71789c6f58c066df707a72c04140c2c7bb7e9c6f58c05c9f83786ec04140f2c4bd439b6f58c0df217b736ec04140c84510429b6f58c08b93b1906fc041404681994a9a6f58c03895568d6fc04140a5a0db4b9a6f58c0216d2ddd6ec041403bf0202c996f58c0a4ef24d86ec0414094f36a25996f58c0421dfbfe72c0414099ad06729a6f58c0bf9a030473c041402e6ddd729a6f58c001a4367172c04140e62a71789c6f58c066df707a72c04140
  bbox:
  - -97.7439267
  - 35.5033707
  - -97.7437223
  - 35.50351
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
    iteration continues; awaiting judge; identity_held, footprint partial
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003670 — Mulvey Mercantile

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. Mulvey Mercantile 1904: 2-storey red brick 50x108ft flush row building, pedimented parapet with dentils, upper paired windows between pilasters, storefront with transom band + sign band, stucco side walls. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `45d44de6-3dd9-4eaa-94d1-b78ffcb4d7ed` v4, score 23.4, dist 16.6 m, area 233.0 m², sources ['Microsoft ML Buildings'].
nearest dist16.6m score23.4 area233 = partial (documented 502m2); assumptive nearest<=25m Main St, identity_held, footprint too-small. Anchor = footprint ring vertex-mean (-97.7438189, 35.50343225), never the NRHP point [-97.74378244999997, 35.50366014000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.7×14.8 m block on footprint PCA axes (u at 52.8°), flat roof, 2 storey(s).
2. Openings: 5 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: storefront, sign_band, band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 8.2 m / total 9.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: identity_held, footprint partial") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003670 Mulvey Mercantile
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held, footprint partial
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. Mulvey Mercantile 1904: 2-storey red brick 50x108ft flush row building, pedimented parapet with dentils, upper paired windows between pilasters, storefront with transom band + sign band, stucco side walls. Model: 1. Massing: footprint-rooted 15.7×14.8 m block on footprint PCA axes (u at 52.8°), flat roof, 2 storey(s). 2. Openings: 5 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: storefront, sign_band, band; wall/roof/accent palette from evidence; lettering not modelled. Match: score 23.4, dist 16.6 m, area 233.0 m², sources ['Microsoft ML Buildings']. nearest dist16.6m score23.4 area233 = partial (documented 502m2); assumptive nearest<=25m Main St, identity_held, footprint too-small. Anchor = footprint ring vertex-mean (-97.7438189, 35.50343225), never the NRHP point [-97 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held, footprint partial
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
