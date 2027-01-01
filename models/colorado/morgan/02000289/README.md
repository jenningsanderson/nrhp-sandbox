---
nrhp_ref: 02000289
name: Morgan County Courthouse and Jail
state: colorado
county: morgan
city: Fort Morgan
address: 225 Ensign and 218 West Kiowa
gers_id: e5ca559e-6b8a-48d0-bed9-8d7c8772d6ce
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.80329448461538
lat: 40.24952235384615
eave_height_m: 8.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000289
sculpt: sculpt.py
anchor:
  lon: -103.80329448461538
  lat: 40.24952235384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005fb7634568f359c0481f4ebbf31f444004464daa6cf359c0b96466b0f31f4440bd68d9a46cf359c074f85a86ee1f4440a58867646bf359c03337df88ee1f4440466925636bf359c06922c731ed1f4440584d7c5a6af359c027614b34ed1f4440b86cbe5b6af359c0f175638bee1f4440d1fc7b3a68f359c003b34291ee1f44403c3da53968f359c0576f1e98ed1f4440a3cc069964f359c0bcaa58a1ed1f4440a9e8fea064f359c08f554acff41f4440bfd6a54668f359c0291a10c6f41f44405fb7634568f359c0481f4ebbf31f4440
  bbox:
  - -103.8035074
  - 40.2494261
  - -103.803015
  - 40.2496585
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000289 — Morgan County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; none; jail building separate, not in footprint. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Moderne/Deco courthouse compound approx 80x135ft 2-story+raised basement, flat composition roof brick parapets, blond brick, paired metal sash pilasters recessed spandrels, 3-story central bay stepped tiers pyramid tower roof; jail separate not modelled. Photo1 viewed.

## Match decision

Chosen GERS `e5ca559e-6b8a-48d0-bed9-8d7c8772d6ce` v2, candidate #0, score 102.9, dist 0.0 m,
area 883.8 m², name Morgan County Administration Building, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.51 'Morgan County Administration Building'"].
Footprint problem: none; jail building separate, not in footprint.
Anchor = footprint ring vertex-mean (-103.80329448461538, 40.24952235384615), never the NRHP point [-103.80334739899996, 40.249600136000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.2×33.1 m block on footprint axes (u at 19.3°,
   front at +v), flat roof, eave 8.8 m / total 11.2 m.
2. Openings/features: 5 front bays, 2 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.8, 0.68, 0.5, 1] roof [0.45, 0.42, 0.4, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 02000289 Morgan County Courthouse and Jail

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 2.5, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 3.5 (mean 2.80)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 3-story stepped central bay/tower with pyramid roof absent and proportions read low/wide vs photo; jail separate not modelled
footprintProblem: one-of-several
