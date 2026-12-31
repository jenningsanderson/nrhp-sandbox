---
nrhp_ref: 73000165
name: Peterborough Unitarian Church
state: new-hampshire
county: hillsborough
city: Peterborough
address: Main and Summer Sts.
gers_id: 574cbec5-267f-46a9-90d0-262317621d8c
overture_version: 2
status: finished
lon: -71.949399692
lat: 42.877968317
eave_height_m: 9.0
total_height_m: 28.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000165
sculpt: sculpt.py
anchor:
  lon: -71.949399692
  lat: 42.877968317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000090882991c4fc51c0a5f21bcb607045402a053818c5fc51c061e86c5c5a704540afc44d57c1fc51c0a8c87c9b59704540c132dbbac0fc51c0c9867f22607045404a89134ec1fc51c022b8db3f60704540a3755435c1fc51c045741948617045407997e6b1c1fc51c0b6e743616170454062cbe149c1fc51c025bf8fb46570454048dc63e9c3fc51c0c03b9e3b667045404e0f6503c4fc51c04f86f42565704540b9910dffc4fc51c0316d495865704540183b866cc5fc51c08dde5ff36070454090882991c4fc51c0a5f21bcb60704540
  bbox:
  - -71.9495498
  - 42.8777346
  - -71.9492633
  - 42.8781199
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 73000165 — Peterborough Unitarian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Brick 53x67ft slate roof, granite base, 5 granite steps across front, 3 doorways with windows above, temple front recessed arcade niches semi-elliptical louvred fans, semi-elliptical pediment fan, modillioned cornice; each side 3 wide two-storied windows semi-round louvred fans in round-head recessed panels; 4-stage steeple/clock tower Wren manner, urn finials, Doric belfry, gold cupola dome + weathervane; 2 chimneys north end; 1926 parish house rear matching materials/style, horse sheds rear. Photo front+side viewed.

## Match decision

confident: score43.9 dist10.1 name Unitarian Univeralist Church class church; rejected 1434m2 commercial candidate (no outline, oversize) and Town Hall/Theatre/Fire Dept name candidates. Chosen GERS `574cbec5-267f-46a9-90d0-262317621d8c` v2, score 43.9,
dist 10.1 m, area 736.6 m². Anchor = footprint ring vertex-mean
(-71.949399692, 42.877968317), never the NRHP point [-71.94963988999996, 42.877857981000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (frame u at -7°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, steps, finials/clocks as documented; lettering not modelled.

Heights eave 9.0 m / total 28.0 m from nomination
form/story count and photo proportion (documented tower heights where stated).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 73000165 Peterborough Unitarian Church
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Make the cupola dome/weathervane gold as documented instead of beige trim, and check chimney placement at the north end.
footprintProblem: none
Brick nave close to documented 53x67ft with slate gable roof, granite base band and five broad front steps.
Four-stage Wren-manner steeple with urn finials, Doric belfry stage, octagonal cupola and weathervane is the correct silhouette.
Three doorways with windows above, pediment fan and three wide two-storey side windows in round-head panels are modelled regularly.
Parish house rear and horse-shed massing explain the larger 736m2 footprint; identity confident by name/class.
Materials lose a point: gold dome and white wood tower detailing are rendered generic trim.
