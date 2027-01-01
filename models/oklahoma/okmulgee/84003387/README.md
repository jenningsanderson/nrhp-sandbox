---
nrhp_ref: '84003387'
name: Okmulgee Colored Hospital
state: oklahoma
county: okmulgee
city: Okmulgee
address: 320 N. Wood Dr.
gers_id: 1388ff1f-9078-4995-a270-890f7bc249d3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.9609739
lat: 35.63423787
eave_height_m: 7.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003387
sculpt: sculpt.py
anchor:
  lon: -95.9609739
  lat: 35.63423787
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007056e99381fd57c0dc4191932ed141406435029681fd57c02a6f47382dd14140126e8d637ffd57c0efb2ba302dd141402ab05b5f7ffd57c07c61325530d14140eed68dd280fd57c0f9de3a5a30d14140e2b5a6d480fd57c01e030d912ed141407056e99381fd57c0dc4191932ed14140
  bbox:
  - -95.9610343
  - 35.6341916
  - -95.9608992
  - 35.6342881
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

# 84003387 — Okmulgee Colored Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. Okmulgee Colored/Black Hospital: 2-storey red brick flat roof parapet with ashlar pediment + HOSPITAL inscription, basket-weave frieze, central 2-storey portico 4 square brick columns arcaded entry, 8 windows/floor front, exterior chimney S, metal fire stairs. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `1388ff1f-9078-4995-a270-890f7bc249d3` v1, score 37.6, dist 2.4 m, area 103.7 m², sources ['OpenStreetMap'].
score 37.6 dist2.4 but area103.7 (12x11m) = partial footprint, too-small; identity by proximity, modelled wider than footprint. Anchor = footprint ring vertex-mean (-95.9609739, 35.63423787), never the NRHP point [-95.96105134999999, 35.634250337000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.0×12.0 m block on footprint PCA axes (u at 26.5°), flat roof, 2 storey(s).
2. Openings: 6 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: portico_front, sign_band, chimney1, fire_escape; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 7.0 m / total 7.8 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band; entry steps at central door. Addresses judge's largest discrepancy ("footprint too-small: footprint too-small/partial") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003387 Okmulgee Colored Hospital
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small/partial
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. Okmulgee Colored/Black Hospital: 2-storey red brick flat roof parapet with ashlar pediment + HOSPITAL inscription, basket-weave frieze, central 2-storey portico 4 square brick columns arcaded entry, 8 windows/floor front, exterior chimney S, metal fire stairs. Model: 1. Massing: footprint-rooted 22.0×12.0 m block on footprint PCA axes (u at 26.5°), flat roof, 2 storey(s). 2. Openings: 6 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: portico_front, sign_band, chimney1, fire_escape; wall/roof/accent palette from evidence; lettering  Match: score 37.6, dist 2.4 m, area 103.7 m², sources ['OpenStreetMap']. score 37.6 dist2.4 but area103.7 (12x11m) = partial footprint, too-small; identity by proximity, modelled wider than footprint. Anchor = footprint ring vertex-mean (-95.9609739, 35.63423787), never the NRHP point [-95.96105134999999,  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 7 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small/partial
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
