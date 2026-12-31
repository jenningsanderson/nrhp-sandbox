---
nrhp_ref: '82002357'
name: St. Georges Cemetery Caretaker's House
state: delaware
county: new_castle
city: St. Georges
address: Kirkwood and St. Georges Rd.
gers_id: ecfb6efd-c7ed-40f2-9e8d-ff0002ba4eff
overture_version: 2
status: finished
lon: -75.66955798181817
lat: 39.56026587272727
eave_height_m: 3.7
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002357
anchor:
  lon: -75.66955798181817
  lat: 39.56026587272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006791370adaea52c0e97129f8b7c743404370010ddbea52c08a69f008b8c74340e367c81ddbea52c0f75965a6b4c743406791370adaea52c098512cb7b4c74340c0ab8a15daea52c01a8c6c42b5c74340d86322a5d9ea52c0bb833353b5c74340671e0ab0d9ea52c0558a7846b6c74340320b4856d9ea52c0558a7846b6c743407fd6a13fd9ea52c0fb1e9a1eb9c7434019c6dd20daea52c0fb1e9a1eb9c743406791370adaea52c0e97129f8b7c74340
  bbox:
  - -75.6696238
  - 39.5602005
  - -75.6695098
  - 39.5603369
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002357 — St. Georges Cemetery Caretaker's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

L shaped, one-and-a-half story, gable roof, brick common bond, slate shingles; one-story porch shelters main entrance in right angle of two wings, four-panel door rectangular transom, porch chamfered piers shaped brackets; symmetrically placed 4/4 double windows on gable ends and 4/4 elsewhere, wooden lintels lug sills; king posts through ridge overhang, foliage bargeboards gable ends; modern aluminum siding addition north end (Text p.24). Photo p.1: two brick gable wings, porch in inner angle, white bargeboard trim, two chimneys, white siding addition at side. Garage candidate/other buildings rejected by exact name.

Identity confidence: confident — top candidate chosen (score 60.3, dist 4.7 m, area 106.9 m2, Overture name "St. Georges Cemetery Caretaker's House", evidence ['dist 4.7m', "name-sim 1.00 'St. Georges Cemetery Caretaker's House'"], Overture height 5.181005954742432). NRHP point [-75.66967549899994, 39.56025987400005] (never the anchor). Anchor = footprint ring vertex-mean (-75.66955798181817, 39.56026587272727), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim, chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 3.7 m, total 6.8 m. Eave 3.7/ridge 6.5 (1.5 story, Photo p.1); Overture height 5.18 m between eave and ridge, consistent. Total 6.8 = chimney/king post.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 82002357 St Georges Cemetery Caretaker's House (NJ18, separate critical judge, did not sculpt)

Final scores: 4.5/3.5/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: Foliage-pattern bargeboards that define the gable ends are reduced to a plain eave band and king-post finial boxes.
footprintProblem: none

Separate critical judge NJ18, did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ18/ and compared with nomination text/photos in cache-NC20 and README/sculpt.py. Renderer ignores wall baseColorTexture (wall material has texture, no baseColorFactor, so it paints walls default tan); materials scored from sculpt.py WALL/ROOF/ACCENT palette + TEXTURE and glTF roof/trim/accent baseColorFactors. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Identity confidence: confident — Overture name "St. Georges Cemetery Caretaker's House", name-sim 1.00, 4.7 m. Massing 4.5: L-shaped 1.5-story twin steep gables, porch in the inner right angle and lower north aluminum-siding addition all read correctly against Photo 1. Openings 3.5: double 4/4 gable-end windows, attic lights, entrance with transom in the angle and symmetric side windows; side/rear rhythm partly inferred. Features 3.5: porch piers, king-post finials, eave trim and steps present; chamfered piers/shaped brackets and gingerbread bargeboards simplified away, chimney pots absent. Materials 3.5: WALL [0.55,0.33,0.27] brick texture, dark slate roof [0.30,0.32,0.36] and pale trim/addition match text/photo, but brick chimneys use dark accent [0.16,0.19,0.26]. Footprint 4.0: 106.9 m2 L-shaped outline with addition is filled accurately, porch occupying the inner angle.
