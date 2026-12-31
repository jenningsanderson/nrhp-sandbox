---
nrhp_ref: '75000227'
name: O'Neill, Buckey, Cabin
state: arizona
county: coconino
city: Grand Canyon
address: Off AZ 64 in Grand Canyon National Park
gers_id: 77afcd34-9369-497f-aa30-f843324fe235
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.14138469
lat: 36.05724884
eave_height_m: 2.9
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000227
sculpt: sculpt.py
anchor:
  lon: -112.14138469
  lat: 36.05724884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000cbc4083c0b095cc0ed2b0fd2530742403608ce740a095cc0dace520d5607424025e593ba09095cc069a3df63550742408a517c2109095cc07a08991a57074240d1f709560b095cc0dec7d11c590742405f679eb70c095cc0ce82f5245507424076ba3d520e095cc01b48179b56074240a5b107a40e095cc0bcfd5eaf55074240166a4df30e095cc0bc5983f755074240bca882f60f095cc00b8d710f53074240cfe8fd350f095cc088241f6052074240bd1e4c8a0f095cc083ddb06d51074240771f36470c095cc0c6d8ae754e074240368f68a70b095cc0cb338a40500742403cf3171f0b095cc02bb28cc34f074240c5387f130a095cc0b832f2c352074240cbc4083c0b095cc0ed2b0fd253074240
  bbox:
  - -112.1415993
  - 36.0570819
  - -112.1411823
  - 36.057407
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000227 — O'Neill, Buckey, Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Buckey O'Neill Cabin: approx 35x20ft round-log cabin, fieldstone chimney west end, board-and-batten gable ends, cement chinking, two original front entrances to two rooms, later cabin row attached to south wall (Buckey O'Neill Lodge). Text+photo viewed.

## Match decision

Chosen GERS `77afcd34-9369-497f-aa30-f843324fe235` v1, score 53.9, dist 2.4 m,
area 656.0 m², name "Buckey O'Neill Cabin", sources ['OpenStreetMap'],
evidence ['dist 2.4m', "name-sim 0.65 'Buckey O'Neill Cabin'"]. merged footprint 656m2 includes attached lodge row; cabin modelled at documented 35x20ft scale within named footprint, identity_held.
Anchor = footprint ring vertex-mean (-112.14138469, 36.05724884), never the NRHP point [-112.14123890899998, 36.05723719900004].
Modelled rect 11.7×9.9 m on footprint PCA axes (u at 14.2°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 4, sides 2, floors [(0.9, 2.3)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.42, 0.3, 0.2, 1] / roof [0.45, 0.4, 0.36, 1] / accent [0.3, 0.42, 0.3, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 2.9 m / total 4.8 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

shrunk to documented 35x20ft centred in merged footprint (depth 9.9->6.1m); two front entrances; board-and-batten gable ends (trim), log/chinking course bands, west fieldstone chimney; green X panes removed. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 75000227 Buckey O'Neill Cabin (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: merged 656m2 footprint includes attached lodge row; modelled depth 9.9m vs documented 35x20ft cabin (approx 10.7x6.1m)
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Round-log cabin mass, board-and-batten gable suggestion and west fieldstone chimney are present, but two original front entrances are absent, log/chinking texture does not read, and green X windows are unevidenced. Named footprint identity is good; merged lodge row caps fit.

## Regression / detail check
Green window accent regression; one window clipped/triangular; chimney evidenced; no dormers/signage invented.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/2/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged 656m2 footprint includes attached lodge row; two original front entrances not both legible
footprintProblem: merged

### Critique
Stage-5 shrank to documented 35x20ft (depth 6.1m) centred in merged footprint, added log/chinking course bands, board-and-batten gable ends and west fieldstone chimney, removed green X panes. Cabin mass/palette now right, but openings are sparse X/triangle shards and only one entrance reads clearly opposite view.

### Regression / detail check
Depth/oversize regression fixed vs stage-3; log bands attached, no floating elements. Window regularity poor/shard-like; chimney evidenced; no invented dormers/signage.
