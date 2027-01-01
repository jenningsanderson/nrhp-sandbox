---
nrhp_ref: 08000852
name: Lassen, Henry, House
state: oklahoma
county: canadian
city: El Reno
address: 605 S. Hoff
gers_id: 781089f3-8b08-4df9-a431-945f9f21c428
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held rescued candidate
lon: -97.94856256
lat: 35.52847909
eave_height_m: 9.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000852.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000852.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000852
sculpt: sculpt.py
anchor:
  lon: -97.94856256
  lat: 35.52847909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000555c6622b67c58c07009c03fa5c34140d8adafbfb67c58c01d0b653ca5c3414031b1f9b8b67c58c0d1c144cda1c341407b3eb95cb37c58c00679e2dea1c3414009f9a067b37c58c027f56569a7c3414009ae4dbeb47c58c081f8af62a7c3414015cf34bcb47c58c034bdc458a6c341407fdb1324b67c58c08dc00e52a6c34140555c6622b67c58c07009c03fa5c34140
  bbox:
  - -97.9486541
  - 35.5283753
  - -97.9484474
  - 35.5285465
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held rescued candidate
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000852 — Lassen, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. Henry Lassen House: Classical Revival, 3rd floor added, imposing 2-storey wraparound porch with tall Ionic columns + entablature, hipped/low roof behind parapet, brick foundation, symmetrical facade balcony over entry. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `781089f3-8b08-4df9-a431-945f9f21c428` v4, rescued Overture candidate (matches file had none/wrong point), area 296.0 m², sources ['Microsoft ML Buildings'].
matches: no candidates. Rescued nearest dist10.2m area296; assumptive identity_held. Anchor = footprint ring vertex-mean (-97.94856256, 35.52847909), never the NRHP point [-97.94865070299994, 35.52860895200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.1×15.5 m block on footprint PCA axes (u at 41.6°), hip roof, 3 storey(s).
2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: porch_tall, balcony, steps, band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 9.5 m / total 11.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band. Addresses judge's largest discrepancy ("identity/footprint held: identity_held rescued candidate") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 08000852 Lassen, Henry, House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. Henry Lassen House: Classical Revival, 3rd floor added, imposing 2-storey wraparound porch with tall Ionic columns + entablature, hipped/low roof behind parapet, brick foundation, symmetrical facade balcony over entry. Model: 1. Massing: footprint-rooted 19.1×15.5 m block on footprint PCA axes (u at 41.6°), hip roof, 3 storey(s). 2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: porch_tall, balcony, steps, band; wall/roof/accent palette from evidence; lettering not modelled. Match: rescued Overture candidate (matches file had none/wrong point), area 296.0 m², sources ['Microsoft ML Buildings']. matches: no candidates. Rescued nearest dist10.2m area296; assumptive identity_held. Anchor = footprint ring vertex-mean (-97.94856256, 35.52847909), never the NRHP point [-97.948650702 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
