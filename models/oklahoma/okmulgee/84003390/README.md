---
nrhp_ref: '84003390'
name: Okmulgee County Courthouse
state: oklahoma
county: okmulgee
city: Okmulgee
address: 300 W. 7th St.
gers_id: 83494df4-f0b3-4a6c-845f-0c10019c1c61
overture_version: 4
status: finished
held_reason: null
lon: -95.97450135
lat: 35.62214332
eave_height_m: 15.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003390.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003390.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003390
sculpt: sculpt.py
anchor:
  lon: -95.97450135
  lat: 35.62214332
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e24a87985cfe57c0c0481e3e9fcf4140d10da8925cfe57c0073763e2a0cf4140f517d57d5bfe57c00d3c52d8a0cf4140258568635bfe57c00fc70446a8cf4140c367ebe060fe57c0866d3079a8cf414093fa57fb60fe57c084e27d0ba1cf4140cf5d5cf45ffe57c01fa74302a1cf4140e19a3bfa5ffe57c0d8b8fe5d9fcf4140e24a87985cfe57c0c0481e3e9fcf4140
  bbox:
  - -95.9746693
  - 35.6220472
  - -95.9743279
  - 35.6223289
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003390 — Okmulgee County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1916 Okmulgee County Courthouse: 4-storey red brick + white limestone, limestone 1st floor, curved rear bay, pedimented entries all sides, paired windows separated by Ionic columns floors 2-3, modillioned cornice, attic with cutaway corners + torch medallions, inscribed frieze, flat roof. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `83494df4-f0b3-4a6c-845f-0c10019c1c61` v4, score 90.0, dist 0.0 m, area 863.7 m², sources ['Microsoft ML Buildings'].
score 90 point-in area863.7 h13.7, margin 75.9; identity confident. Anchor = footprint ring vertex-mean (-95.97450135, 35.62214332), never the NRHP point [-95.97451847299999, 35.622292075000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.3×29.5 m block on footprint PCA axes (u at 0.8°), flat roof, 4 storey(s).
2. Openings: 7 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: portico_pavilion, band, sign_band, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 15.5 m / total 16.5 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

## Judge reviews

# Judge — 84003390 Okmulgee County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1916 Okmulgee County Courthouse: 4-storey red brick + white limestone, limestone 1st floor, curved rear bay, pedimented entries all sides, paired windows separated by Ionic columns floors 2-3, modillioned cornice, attic with cutaway corners + torch medallions, inscribed frieze, flat roof. Model: 1. Massing: footprint-rooted 29.3×29.5 m block on footprint PCA axes (u at 0.8°), flat roof, 4 storey(s). 2. Openings: 7 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: portico_pavilion, band, sign_band, steps; wall/roof/accent palette from evidence; lettering not mode Match: score 90.0, dist 0.0 m, area 863.7 m², sources ['Microsoft ML Buildings']. score 90 point-in area863.7 h13.7, margin 75.9; identity confident. Anchor = footprint ring vertex-mean (-95.97450135, 35.62214332), never the NRHP point [-95.97451847299999, 35.622292075000075]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 7 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
