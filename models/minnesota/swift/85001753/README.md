---
nrhp_ref: '85001753'
name: Church of St. Francis Xavier--Catholic
state: minnesota
county: swift
city: Benson
address: 13th St., N. and Montana Ave.
gers_id: 95594c6c-2719-4510-a815-553fc7544e0d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.59769672
lat: 45.31823121
eave_height_m: 9.0
total_height_m: 28.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001753.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001753.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001753
sculpt: sculpt.py
anchor:
  lon: -95.59769672
  lat: 45.31823121
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d48cfb453fe657c021f6f873c0a84640904946ce42e657c0e4eb7c89c2a846408336943545e657c0adf1e379baa84640c6a1235e43e657c0a77c6363b9a846401f189bb143e657c07888354bb8a8464027439fd93fe657c026aab706b6a846407a5b9f283fe657c0c581a158b8a846406f0f42403ee657c00186e5cfb7a846408871edfa3be657c05138166fbfa846408c6a6c0a3fe657c014d2753cc1a84640d48cfb453fe657c021f6f873c0a84640
  bbox:
  - -95.5979742
  - 45.318055
  - -95.5974109
  - 45.3184368
publishable: false
footprint_problem: too-big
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
    iteration continues
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001753 — Church of St. Francis Xavier--Catholic

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1917 Masqueray Renaissance church, tan Hebron brick + gray Bedford limestone, Latin cross plan, west facade projecting narthex with three-bay Tuscan portico (four engaged columns, entablature, balustrade), bullseye window, three entrances, square two-story tower with arched openings, corner pedestals/urns/balustrade, polygonal metal dome on octagonal base + cross, large round-arched stained windows, transepts, gabled parapets. Photos viewed.

## Match decision

Chosen GERS `95594c6c-2719-4510-a815-553fc7544e0d` v4, score 39.0, dist 1.0 m,
area 1119.5 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 1.0m'].
awaiting judge; footprint 1119m2 includes transept/ML inflation, church modelled to Latin-cross plan within it. Anchor = footprint ring vertex-mean (-95.59769672, 45.31823121), never the NRHP point [-95.59792375799998, 45.31829879000003].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -18..18, v -8..8 m at -22.6°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.72, 0.6, 0.44, 1], roof [0.3, 0.28, 0.27, 1], accent [0.82, 0.79, 0.72, 1], texture brick.
Heights eave 9.0 m / total 28.0 m. Eave 9m, nave ridge 13.2m, dome+cross ~28.6m from photo proportion (tower dominates facade).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85001753 Church of St. Francis Xavier--Catholic

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: 1119.5 m2 footprint is inflated beyond the Latin-cross church modelled within it, and the west facade's triangular pediment/gabled parapets are missing behind the portico
footprintProblem: too-big

Massing/roof: Latin-cross plan with transepts, projecting narthex, square tower and polygonal dome on octagonal base with cross are recognisable and correctly proportioned in height. Openings/bays: three entrances, bullseye window, large round-arched stained windows and tower arched openings follow the nomination. Features: three-bay Tuscan portico with four columns, entablature box, balustrade rail and steps present; corner pedestals/urns absent. Materials/color: tan Hebron brick, Bedford limestone trim and dark roof/dome correct. Footprint fit: score 39.0/dist 1.0 m but footprint area includes transept/ML inflation, so exact placement of the modelled cross plan inside it is uncertain.

Regression/detail check: stage-3 portico/rail/band/cross keep arched openings regular; dome-plus-cross silhouette is correct (not a spire/statue), no chimney/dormer invented.
