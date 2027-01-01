---
nrhp_ref: '04000131'
name: Avant's Cities Service Station
state: oklahoma
county: canadian
city: El Reno
address: 220 S. Choctaw
gers_id: 35f13ed2-664c-4888-b204-3435fe20a7aa
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held rescued candidate
lon: -97.95523165
lat: 35.53163475
eave_height_m: 4.2
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000131
sculpt: sculpt.py
anchor:
  lon: -97.95523165
  lat: 35.53163475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c67c8c2217d58c051f52b9d0fc44140127d8857237d58c004fcbf8f0fc4414047061445237d58c078b5dc9909c4414042f053b0217d58c0c5ae48a709c441400c67c8c2217d58c051f52b9d0fc44140
  bbox:
  - -97.9552821
  - 35.531543
  - -97.9551812
  - 35.5317265
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held rescued candidate
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000131 — Avant's Cities Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1933 Art Moderne Avant's Cities Service: 1-storey concrete L-plan, flat roof, office with large windows + pilasters, service bays with overhead doors N, later car-wash bays, pump island canopy E (noncontributing, not modelled), once white/green, later blue. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `35f13ed2-664c-4888-b204-3435fe20a7aa` v4, rescued Overture candidate (matches file had none/wrong point), area 175.8 m², sources ['Microsoft ML Buildings'].
matches: no candidates. Rescued nearest dist16.2m area176 9x20m W of point on Choctaw; assumptive identity_held. Anchor = footprint ring vertex-mean (-97.95523165, 35.53163475), never the NRHP point [-97.95502109499995, 35.53152238100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.1×8.7 m block on footprint PCA axes (u at -88.9°), flat roof, 1 storey(s).
2. Openings: 3 front bays, 5 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: garage_bays, sign_band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 4.2 m / total 4.8 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held rescued candidate") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04000131 Avant's Cities Service Station
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1933 Art Moderne Avant's Cities Service: 1-storey concrete L-plan, flat roof, office with large windows + pilasters, service bays with overhead doors N, later car-wash bays, pump island canopy E (noncontributing, not modelled), once white/green, later blue. Model: 1. Massing: footprint-rooted 20.1×8.7 m block on footprint PCA axes (u at -88.9°), flat roof, 1 storey(s). 2. Openings: 3 front bays, 5 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: garage_bays, sign_band; wall/roof/accent palette from evidence; lettering not modelled. Match: rescued Overture candidate (matches file had none/wrong point), area 175.8 m², sources ['Microsoft ML Buildings']. matches: no candidates. Rescued nearest dist16.2m area176 9x20m W of point on Choctaw; assumptive identity_held. Anchor = footprint ring vertex-mean (-97.95523165, 35.53163475), never t Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
