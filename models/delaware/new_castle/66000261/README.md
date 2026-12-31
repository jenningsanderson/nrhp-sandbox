---
nrhp_ref: '66000261'
name: Holy Trinity
state: delaware
county: new_castle
city: Wilmington
address: 7th and Church Sts.
gers_id: 9988390d-119e-4321-848c-671f29d1322c
overture_version: 2
status: finished
lon: -75.54056487333334
lat: 39.73853471333334
eave_height_m: 6.1
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000261
anchor:
  lon: -75.54056487333334
  lat: 39.73853471333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000008de843bc9ae252c09ca8007388de4340d5aeaeaf9ae252c04a0c022b87de4340edf318e599e252c03ea6fff686de4340a516a5df99e252c0a4cdcc2786de4340825a67d798e252c07449303086de4340d025c1c098e252c092205c0185de4340adce7bad95e252c0a4b95f4f85de43405a2c45f295e252c0ddbf68458ade4340d7789f9996e252c0d18778358ade43408fb234a696e252c02a430bbf8ade4340adf6555e97e252c0b9cfe0a58ade43400cff8e4d97e252c03090b1248ade4340525d65129ae252c0e93f10c589de434070bb2b169ae252c0e454c61a89de43408de843bc9ae252c09ca8007388de4340
  bbox:
  - -75.5406943
  - 39.738434
  - -75.5403856
  - 39.7386092
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000261 — Holy Trinity

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text + Photos pp.1-4 viewed. Holy Trinity (Old Swedes) Church 1698-99: 'measuring 66 x 36 ft, rectangular with hooded gable ends, native graystone, walls 3 ft thick and 20 ft high', 'large arched porch of stone and brick added on south side' (1749), 'tower and belfry, stone and brick, 12x14 ft and 34 ft in height, added at west end' (1802), steep shingled gable roof; photos show brick tower, white belfry/cupola with dome, arched windows/door, gabled south porch with large arch.

Match decision: Top candidate chosen: Overture name 'Old Swedes Church', religious/church class, score 68.5, dist 1.5 m, polygon-overlap 1.00, area 372.2 m2. Footprint south strip (v-11.1) extends beyond porch along nave, likely merged porch/wall; porch modelled mid-south only per photos.
Identity confidence: confident (name/class/overlap). Chosen GERS 9988390d-119e-4321-848c-671f29d1322c v2,
score 68.5, dist 1.5 m, area 372.2 m2,
Overture height 3.3302605152130127, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Old Swedes Church',
evidence ['dist 1.5m', 'polygon-overlap 1.00 of footprint']. NRHP point [-75.54060453046614, 39.73845606149119] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54056487333334, 39.73853471333334), unverified.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/dormers/shutters as documented; lettering not modelled.

Form: graystone nave steep gable, west brick tower + white belfry/cupola, arched south porch.
Heights: eave 6.1 m, total 14.8 m. Nave walls 6.1 m (20 ft text), ridge 11.0 m; tower+belfry/cupola 14.8 m (34 ft tower text + cupola in photos); Overture height 3.33 m not used.
Footprint problem: south footprint strip longer than porch; porch modelled per photos.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 66000261 (Delaware New Castle tranche NJ4, wave 1)

Separate critical judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ4/ and compared against cached nomination text/photos (cache-NC4) and sculpt.py/README. Note the isometric renderer ignores textures and its painter sorting can hide far-side openings, so materials/openings were also checked in sculpt.py.

Final scores: 4.0/3.5/3.5/3.0/3.5 = 3.5
Verdict: PASS
Largest discrepancy: West tower is stone-grey like the nave instead of brick, and the cupola is a cone rather than the domed belfry cap in the photos.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Massing: steep-gabled graystone nave (20 ft walls), west tower with white belfry, and gabled south porch match text dims and 1967 photos; silhouette recognisable. Openings: tall arched nave windows, east arched window, tower door/windows and large porch arch; south side carries extra arched windows beyond the one-each-side-of-porch photo rhythm. Features: porch arch, belfry openings, finial and buttress-like piers present; cupola cone vs domed cap is the main silhouette miss. Materials: native graystone and shingled roof right, but brick tower not differentiated from nave stone. Footprint: south strip extends beyond the porch (merged porch/wall), porch modelled mid-south per photos. Identity confidence: confident (Overture name 'Old Swedes Church', class and polygon overlap).
