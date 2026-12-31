---
nrhp_ref: '85001849'
name: Cranz, Frank F., House
state: arizona
county: santa_cruz
city: Nogales
address: 408 Arroyo
gers_id: 0305e98f-862a-4f6b-aed3-97e474b1c969
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.9403601
lat: 31.33860751
eave_height_m: 4.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001849.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001849.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001849
sculpt: sculpt.py
anchor:
  lon: -110.9403601
  lat: 31.33860751
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e8ecaefd2ebc5bc004e04499b2563f405e317e7530bc5bc0c0f8b369b6563f40ff9b72e030bc5bc0597a7e62ae563f4076e9150530bc5bc014da28a1aa563f409b971ea82ebc5bc0c10f1835a9563f40d770ec342dbc5bc00860b994a9563f40ef5932222cbc5bc0ad78d965ae563f4018e714892ebc5bc0cddab7a4b4563f40e8ecaefd2ebc5bc004e04499b2563f40
  bbox:
  - -110.9404832
  - 31.3385194
  - -110.9401937
  - 31.3387209
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001849 — Cranz, Frank F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1901-07 Frank Cranz House, largest Queen Anne residence in Nogales, 1.5-story 50x50ft tufa-stone random-coursed ashlar, hip roof asphalt shingles with conical turret, shingled turret walls, stone water table, boxed cornice, arcaded wrap-around veranda, recessed corner entry, 1/1 double-hung wood windows leaded-glass top sash.

## Match decision

Chosen GERS `0305e98f-862a-4f6b-aed3-97e474b1c969` v1, score 36.0, dist 4.0 m,
area 372.8 m², sources OpenStreetMap. Score36.0 dist4.0m area372.8m2 margin 16.4; larger than 50x50ft=232m2 core because footprint includes veranda/turret, modelled as stone core + veranda + turret within it.
Anchor = footprint ring vertex-mean (-110.94036010, 31.33860751), never the NRHP point
(-110.94051334699998, 31.338657624000064).

## Model / stages / palette / heights

1. Massing: stone core hip roof + round turret + veranda slab.
2. Openings/features: windows on core front/side walls, recessed corner entry, veranda arches/columns.
3. Refinement: conical turret roof, water-table/cornice bands.
5. Fix round (stage-5): elongated 22×13 m core rebuilt as documented 50×50 ft square (15.2×15.2 m) with turret at the corner; flat veranda slabs replaced by shed-roofed wrap-around veranda with arcaded arch bays between columns; shingled turret upper walls distinguished; unevidenced chimney removed. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-10,5.2] v[-7.6,7.6] m, u at -37°),
not on the full footprint bounding box. Heights eave 4.2 m / total 7.8 m:
Eave 4.2m 1.5-story, main hip 6.2m, turret cone total 7.8m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001849 (independent, az2-0 Santa Cruz)

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: stone core is elongated 22x13m instead of the documented roughly 50x50ft square and the arcaded wrap-around veranda is flat slabs on plain columns
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001849.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Hip roof, conical turret, water-table/cornice bands and recessed entry are present, but turret is a large blank cylinder, shingled turret walls and leaded-glass sash are not distinguished, and veranda arches are absent. Footprint includes veranda/turret zone. Detail check: chimney added without clear evidence; windows regular.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: 372.8m2 footprint including veranda/turret zone remains well over the documented 50x50ft core and turret reads as a large blank cylinder
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Square 15.2m core, shed-roofed arcaded wrap veranda, distinguished shingled turret walls and chimney removal improve stage-3 elongation. Hip/conical roofs, bands and recessed entry retained; leaded sash not legible.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
