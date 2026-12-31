---
nrhp_ref: '00001126'
name: Cave Creek Service Station
state: arizona
county: maricopa
city: Cave Creek
address: 6141 Cave Creek Rd.
gers_id: c4be6229-509b-4a36-8ab8-b923be410d42
overture_version: 2
status: finished
held_reason: null
lon: -111.94816514
lat: 33.83204038
eave_height_m: 3.6
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001126
sculpt: sculpt.py
anchor:
  lon: -111.94816514
  lat: 33.83204038
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005a7d1a9cadfc5bc0e1af6e6182ea40400b7bdae1affc5bc01c2444f982ea40402375f16db0fc5bc0a248522d7dea404071773128aefc5bc067d47c957cea40405a7d1a9cadfc5bc0e1af6e6182ea4040
  bbox:
  - -111.9482684
  - 33.831927
  - -111.9480963
  - 33.832122
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001126 — Cave Creek Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Streamline Moderne prefabricated steel service station, white with red trim, glass office, service bay, storage/restrooms, elongated canopy 12x32.5ft on two square pinstripe columns. Photos 1-2 viewed.

## Match decision

Chosen GERS `c4be6229-509b-4a36-8ab8-b923be410d42` v2, score 90.0, dist 0.0 m,
area 257.0 m², margin vs next listed candidate 49.4.
score90 point-in-footprint, area257m2 includes canopy; confident.
Anchor = footprint ring vertex-mean (-111.94816514, 33.83204038), never the NRHP point
(-111.94820481499994, 33.83205228500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

Heights eave 3.6 m / total 4.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.92, 0.91, 0.88, 1], roof [0.62, 0.16, 0.12, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 00001126 Cave Creek Service Station

Scores: 4/3.5/4/4/4.5 = 4.00
Verdict: PASS
Largest discrepancy: canopy is a flat slab rather than Streamline Moderne curved/thickened form, and glass renders as bowties
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Confident point-in footprint including canopy. White station block, elongated canopy on two square columns, red trim/pinstriping, glass office and service-bay doors make the defining service-station form immediately legible in both elevations. Openings are regular but bowtie shards. Palette from sculpt.py/README: white walls, red roof/trim, dark glass; flat roofs are pale inset slabs with red edge bands.

Regression/detail: canopy attached and supported, no floating openings over notches, no roofless range, red bands are documented trim not accent-black misuse, no unevidenced chimney/dormer/signage/lettering. Footprint 4.5: score 90 point-in, margin 49.4.
