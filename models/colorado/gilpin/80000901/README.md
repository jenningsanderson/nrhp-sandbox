---
nrhp_ref: 80000901
name: Winks Panorama
state: colorado
county: gilpin
city: Pinecliffe
address: SW of Pinecliffe
gers_id: a059dae7-11dc-4f97-acae-f534c3bcf1e5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.4573537
lat: 39.9210304625
eave_height_m: 8.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000901
sculpt: sculpt.py
anchor:
  lon: -105.4573537
  lat: 39.9210304625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000070143a0445d5ac0447fb273e4f54340bf51e1be445d5ac05454fd4ae7f54340827577f8465d5ac06030c912e7f54340c408e1d1465d5ac02cfb647be3f543408364a659455d5ac0c1e84da0e3f5434060eae74d455d5ac06ff02a10e2f54340b378b130445d5ac063e64c24e2f543401fd0e341445d5ac0ea7b687ae4f54340070143a0445d5ac0447fb273e4f54340
  bbox:
  - -105.4574567
  - 39.9209614
  - -105.457287
  - 39.921121
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000901 — Winks Panorama

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Three-story wood/stone lodge rectangular cropped NW/SW 45deg corners irregular wing, NW main facade three bays SE three bays, stone/shingle sides, gabled roof dormers, first/basement stone, second gallery north/west/south stone piers red timber posts, second gallery+third green wood shingle balloon frame white trim, medium gable corniced eaves three gabled dormers east+west, two native rock chimneys south+northeast, simple flat windows single/double/fixed/double-hung. Photo 1 viewed dark shingle 3-story gable dormer/gallery. Boundary Increase 13001035 same GERS, modelled once here.

## Match decision

Chosen GERS `a059dae7-11dc-4f97-acae-f534c3bcf1e5` v2, score 38.8, dist 1.2 m,
area 178 m², sources OpenStreetMap, Microsoft ML Buildings. score38.8 dist1.2m margin36.1; same GERS as 13001035 boundary increase (district) - primary ref here, duplicate flagged. Footprint 17.5x13.5m.
Anchor = footprint ring vertex-mean (-105.4573537, 39.9210304625), never the NRHP point
(-105.45737136999998, 39.920995606000076).

## Model / stages / palette / heights

1 stone lower + green shingle upper gable block; 2 three-bay windows front/sides, door; 3 gallery shed roof/posts, dormers, rock chimneys. Palette stone/green shingle/white trim.

Heights eave 8.4 m / total 11.2 m: Eave 8.4/total 11.2m three stories inferred; Overture 3.13m rejected.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 80000901 Winks Panorama (gilpin, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2.5/2.5/3/3.5 = 2.90
Verdict: HELD
Largest discrepancy: Three-story gabled lodge with dormers/chimneys present, but second-story gallery on stone piers/red posts, cropped corners and stone-vs-green-shingle division are missing/garbled.
footprintProblem: none

Footprint size plausible; same GERS as boundary increase modelled once. Palette stone/green shingle/white trim plausible.
