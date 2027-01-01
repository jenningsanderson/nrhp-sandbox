---
nrhp_ref: '78002220'
name: Southern Hotel
state: oklahoma
county: canadian
city: El Reno
address: 319 S. Grand St.
gers_id: 856354ca-1855-4573-9331-bb5d8c8a237c
overture_version: 4
status: finished
held_reason: null
lon: -97.95795004
lat: 35.53092939
eave_height_m: 10.5
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002220
sculpt: sculpt.py
anchor:
  lon: -97.95795004
  lat: 35.53092939
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000309dd66d507d58c035cb0aea00c441405e5dbaee527d58c0be52f1da00c44140edd286c3527d58c05c2c561eeec34140c1806fe44b7d58c003571e49eec3414092fcd2ec4b7d58c01f4ab4e4f1c34140afca2a114d7d58c0e48d27ddf1c34140ea86b7184d7d58c000f7860cf5c3414001eb2752507d58c0a0c03bf9f4c34140309dd66d507d58c035cb0aea00c44140
  bbox:
  - -97.9581868
  - 35.5307043
  - -97.9577571
  - 35.5312779
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002220 — Southern Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed. Southern Hotel: 3-storey brick/reinforced-concrete 85x125ft new section joined over alley to older 3-storey 50x125ft 1906 section, >200ft W facade on Grand, regular sash windows, flat roof parapet, large painted SOUTHERN HOTEL sign. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `856354ca-1855-4573-9331-bb5d8c8a237c` v4, rescued Overture candidate (matches file had none/wrong point), area 1360.8 m², sources ['Microsoft ML Buildings'].
matches: no candidates. Rescued nearest dist4.6m area1361; identity confident by size, complex footprint. Anchor = footprint ring vertex-mean (-97.95795004, 35.53092939), never the NRHP point [-97.95780071499996, 35.53066283000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 49.9×27.2 m block on footprint PCA axes (u at -66.9°), flat roof, 3 storey(s).
2. Openings: 10 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: sign_band, band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 10.5 m / total 11.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex: rescued candidate, complex footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002220 Southern Hotel
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex: rescued candidate, complex footprint
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed. Southern Hotel: 3-storey brick/reinforced-concrete 85x125ft new section joined over alley to older 3-storey 50x125ft 1906 section, >200ft W facade on Grand, regular sash windows, flat roof parapet, large painted SOUTHERN HOTEL sign. Model: 1. Massing: footprint-rooted 49.9×27.2 m block on footprint PCA axes (u at -66.9°), flat roof, 3 storey(s). 2. Openings: 10 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: sign_band, band; wall/roof/accent palette from evidence; lettering not modelled. Match: rescued Overture candidate (matches file had none/wrong point), area 1360.8 m², sources ['Microsoft ML Buildings']. matches: no candidates. Rescued nearest dist4.6m area1361; identity confident by size, complex footprint. Anchor = footprint ring vertex-mean (-97.95795004, 35.53092939), never the NRH Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: footprint complex: rescued candidate, complex footprint
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
