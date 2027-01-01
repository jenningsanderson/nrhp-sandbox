---
nrhp_ref: '77000771'
name: Swift County Courthouse
state: minnesota
county: swift
city: Benson
address: 301 14th St. N
gers_id: a5d7377a-5b64-42a1-9ab6-1a87d0e94c0b
overture_version: 2
status: finished
held_reason: null
lon: -95.60115212
lat: 45.31710572
eave_height_m: 11.0
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000771
sculpt: sculpt.py
anchor:
  lon: -95.60115212
  lat: 45.31710572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000052450b376e657c01530cbe891a84640dc7cc80075e657c0292ca7f397a846404449edea7ae657c0e087de3d9ba8464097a36c367be657c0d50d6f319aa846403e586bcd7be657c0f8e351859aa846403795fbd37ce657c0b976fddd96a846403a0664af77e657c055a3570394a846401616dc0f78e657c0620f92aa92a84640052450b376e657c01530cbe891a84640
  bbox:
  - -95.6013689
  - 45.3169528
  - -95.6008913
  - 45.3172376
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000771 — Swift County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1897-98 three-story brick+Kasota stone Richardsonian Romanesque courthouse on rusticated limestone foundation, four-story corner tower with gabled/pyramidal roof, triple-arched projecting entry with granite columns, projecting pavilions, central gables with finials each facade, pressed-metal cornices, stone frieze/tympani. Photos viewed.

## Match decision

Chosen GERS `a5d7377a-5b64-42a1-9ab6-1a87d0e94c0b` v2, score 90.0, dist 0.0 m,
area 596.6 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
awaiting judge. Anchor = footprint ring vertex-mean (-95.60115212, 45.31710572), never the NRHP point [-95.60118819699994, 45.31714425900003].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -15..15, v -11..11 m at -21.4°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.5, 0.32, 0.26, 1], roof [0.26, 0.26, 0.3, 1], accent [0.78, 0.7, 0.56, 1], texture brick.
Heights eave 11.0 m / total 20.0 m. Eave 11m, tower total 20.2m from three-story+four-story tower form/photo; Overture height 10.9m corroborates eave.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 77000771 Swift County Courthouse

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.5/3.5/3.0/3.5/4.0 = 3.5
Verdict: PASS
Largest discrepancy: projecting pavilions and central gables with finials on each facade are replaced by a plain hipped roof, and pressed-metal cornice/stone frieze detail is only a band
footprintProblem: none

Massing/roof: three-story 30x22 m block, four-story corner tower with pyramidal roof, secondary corner turret and projecting triple-arched entry match the photo massing. Openings/bays: regular three-row rhythm with arched ground floor and triple entry arches; side/rear rows generic. Features: entry granite columns, steps, cornice/foundation bands, tower band and tall chimney present; finials/tympani absent. Materials/color: brick with Kasota-stone-toned trim and dark roof correct. Footprint fit: point-in-footprint score 90/dist 0, 596.6 m2 footprint versus 660 m2 bounding rectangle including towers/entry.

Regression/detail check: stage-3 columns/bands/chimney/steps keep windows regular; chimney and tower finial pole are distinct, no dormers or statue-like silhouette invented.
