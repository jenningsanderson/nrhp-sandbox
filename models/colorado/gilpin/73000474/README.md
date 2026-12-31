---
nrhp_ref: 73000474
name: Central City Opera House
state: colorado
county: gilpin
city: Central City
address: Eureka St.
gers_id: 794baa8a-f305-41a3-bf92-e8ad64552c25
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.51363968000001
lat: 39.801154780000005
eave_height_m: 8.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000474
sculpt: sculpt.py
anchor:
  lon: -105.51363968000001
  lat: 39.801154780000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000019c0a5addb605ac0051901158ee643403b31900cde605ac015a6947c91e643408d823babe0605ac0db85e63a8de64340922232ace2605ac054ae4be889e643407bd22e4be0605ac086e2337e86e6434019c0a5addb605ac0051901158ee64340
  bbox:
  - -105.513835
  - 39.8009794
  - -105.5134081
  - 39.8013149
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 1.0
  - 1.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000474 — Central City Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Renaissance Revival stone opera house walls 4ft stone brick near roof, north facade double-pitched shed/false mansard flanked two hipped roofs boxed cornices OPERA HOUSE lettering (not modelled), hooded oculus vent crown, symmetrical facade four arched 4/4 windows balcony level radiating voussoirs, curved wooden balcony center brackets balustrade, two centered double-door entrances lunettes Roman arch vaults, side wing double doors segmental arches, west windowless stone wall fire doors balconies/stairs, east two long fire balconies. Photo 1 viewed confirms mansard center, oculus, balcony, arched doors.

## Match decision

Chosen GERS `794baa8a-f305-41a3-bf92-e8ad64552c25` v2, score 115.0, dist 0.0 m,
area 599 m², sources OpenStreetMap. score115 name-sim1 point-in dist0; footprint 35.3x17.0m includes wings/courtyard L addition, main hall modelled full width flagged.
Anchor = footprint ring vertex-mean (-105.51363968000001, 39.801154780000005), never the NRHP point
(-105.51361625899995, 39.801097791000075).

## Model / stages / palette / heights

1 stone hall false-mansard center + hip wings; 2 four arched upper windows, four arched doors front; 3 curved balcony approx straight, oculus disc, cornice, side balconies. Palette grey stone, dark roof, cream trim.

Heights eave 8.6 m / total 12.4 m: Eave 8.6/total 12.4m inferred tall hall+mansard from photo.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 73000474 Central City Opera House (gilpin, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 1.5/1/1.5/3.5/3 = 2.10
Verdict: HELD
Largest discrepancy: False-mansard centre, hooded oculus, four arched windows, curved balcony and arched doors in photo are not legible; render is a broken roof slab with floating oculus disc and stick balcony, front facade missing.
footprintProblem: merged

Footprint includes wings/courtyard, main massing fills it approx. Stone palette plausible. Major re-sculpt of front needed.
