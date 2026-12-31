---
nrhp_ref: 86000187
name: US Post Office, Federal Building, and Federal Courthouse--Sterling Main
state: colorado
county: logan
city: Sterling
address: Third and Popular Sts.
gers_id: bdfb558b-ed9a-4af6-972b-9f834e373103
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.20802724
lat: 40.62487598
eave_height_m: 15.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000187
sculpt: sculpt.py
anchor:
  lon: -103.20802724
  lat: 40.62487598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009eaa8c904bcd59c036b79d1100504440355772ba51cd59c0f19bc24a05504440869cad7257cd59c0171fb0bcf54f4440b94f334951cd59c05b3a8b83f04f44409eaa8c904bcd59c036b79d1100504440
  bbox:
  - -103.2084624
  - 40.6245274
  - -103.2077371
  - 40.6251615
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000187 — US Post Office, Federal Building, and Federal Courthouse--Sterling Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; merged block footprint 2200m2; modelled 4-story federal block only. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

4-story rectangular tan brick federal building sandstone 1st floor, Beaux-Arts flat asphalt roof (orig hipped tin), projecting wings, cast-stone eagle entrance, regular sash. Photo1 viewed. Footprint merged block.

## Match decision

Chosen GERS `bdfb558b-ed9a-4af6-972b-9f834e373103` v2, candidate #0, score 34.1, dist 5.9 m,
area 2200.1 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 5.9m'].
Footprint problem: merged block footprint 2200m2; modelled 4-story federal block only.
Anchor = footprint ring vertex-mean (-103.20802724, 40.62487598), never the NRHP point [-103.20788871699995, 40.624686618000055].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34×22 m block on footprint axes (u at 60.5°,
   front at +v), flat roof, eave 15.0 m / total 16.0 m.
2. Openings/features: 7 front bays, 4 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.66, 0.5, 1] roof [0.4, 0.38, 0.36, 1],
   texture brick/sandstone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 86000187 US Post Office, Federal Building, and Federal Courthouse--Sterling Main

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3.5, features 2.5, materials/color 3.5, footprint fit 2 (mean 3.00)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: projecting wings, sandstone first floor and cast-stone eagle entrance absent; merged 2200m2 block footprint vs modelled federal block
footprintProblem: too-big
