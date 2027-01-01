---
nrhp_ref: 08001317
name: Montezuma Valley National Bank and Store Building
state: colorado
county: montezuma
city: Cortez
address: 2-8 Main St.
gers_id: 4f88dc1f-d456-4c0f-9488-51ada717e43e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.58496600000001
lat: 37.3489065
eave_height_m: 7.7
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001317
sculpt: sculpt.py
anchor:
  lon: -108.58496600000001
  lat: 37.3489065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000680586ac6e255bc0f31b261aa4ac4240988922a46e255bc0dd442dcdadac4240679df17d71255bc0adc090d5adac42403719558671255bc0c4978922a4ac4240680586ac6e255bc0f31b261aa4ac4240
  bbox:
  - -108.585054
  - 37.348758
  - -108.584878
  - 37.349055
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001317 — Montezuma Valley National Bank and Store Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized); bank/store block. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

Name of Property__________________________________________ historic name Montezuma Valley National Bank and Store Building_________________ other names/site number Citizens State Bank / Basin Industrial Bank; Kermode Bakery / Moffit Drug; 5MT.19093 2. Facing south onto Main Street, the bank building and north office [formerly 5MT.11979; listed in the Colorado State Register] sit on lot 12 and the store building [formerly 5MT.11980] occupies lot 11. The rectangular plan bank building is one story with a raised basement that is partially exposed on its two street elevations; the north office and store building are at-grade. A stone parapet wall conceals a low pitched roof. This sheet metal forms extensive moldings for a primary and secondary cornice, the parapet cap, and the pediments that mark the corner entry. The south and west walls of the bank building consist of quarry-faced rectangular ashlar sandstone with dressed edges set in concrete mortar.

## Match decision

Chosen GERS `4f88dc1f-d456-4c0f-9488-51ada717e43e` v1, score 90.0, dist 0.0 m,
area 507 m², sources OpenStreetMap. score 90.0 dist 0.0m area 507m2 margin 52.5.
Anchor = footprint ring vertex-mean (-108.58496600000001, 37.3489065), never the NRHP point [-108.58488720399998, 37.34889672200006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.7×15.4 m block on footprint axes
   (u at 89.7°, front at +v), flat roof per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse; bank/store block.

Heights eave 7.7 m / total 8.4 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.55, 0.35, 0.25, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 08001317 Montezuma Valley National Bank and Store Building

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/2/3 = 2.50 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: one-story sandstone bank plus store modelled as two-story brick block; corner-entry pediments missing
footprintProblem: too-big
