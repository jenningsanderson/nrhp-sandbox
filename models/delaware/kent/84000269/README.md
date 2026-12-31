---
nrhp_ref: '84000269'
name: Mifflin-Marim Agricultural Complex
state: delaware
county: kent
city: Dover
address: DE 9
gers_id: 6e11c64b-e2b6-4f21-9828-4942ee02f977
overture_version: 4
status: finished
lon: -75.50123675
lat: 39.2112535
eave_height_m: 6.0
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000269
anchor:
  lon: -75.50123675
  lat: 39.2112535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000375c9a1114e052c0777b5a8f0c9b4340e917db5a15e052c02a9c93cd0b9b43409c0a027514e052c0ea2e3f26089b4340ea4ec12b13e052c0370e06e8089b4340375c9a1114e052c0777b5a8f0c9b4340
  bbox:
  - -75.5013034
  - 39.2111862
  - -75.5011701
  - 39.2113208
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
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

# 84000269 — Mifflin-Marim Agricultural Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Mifflin-Marim Agricultural Complex dwelling (east side Route 9, Dover vicinity), c.1820, modelled; contributing outbuildings north/east (cow barn, dairy, stable, corncrib/granary, sheds; Photos 3,5) NOT modelled. Evidence: NPS Text Sec.7+continuation + Photos 1,3,5 viewed. Five-bay center-hall 2-story brick dwelling, ell plan with low 2-story rear wing (two rooms, brick bearing wall, north rear porch entrance, rebuilt rear fireplace), raised foundation/full basement, Flemish-bond facade, gable roof, porch across centre bays with pale shutters (Photo 1). MATCH: top candidate chosen, score 39.8, dist 0.2 m, area 95.9 m2, clean 13.2x7.2 m rectangle = main block; second candidate 997c192b (score 31.9, dist 8.1 m, 33.9 m2) immediately east/rear read as the rear wing and included as second FOOTPRINT. 144.2 m2 candidate north is an outbuilding, rejected. Anchor unverified.
Frame u at -69.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: moderate-high (unnamed footprint, position/size/form) — chosen GERS 6e11c64b-e2b6-4f21-9828-4942ee02f977 v4,
score 39.8, dist 0.2 m, area 95.9 m2,
Overture height 6.974958419799805, name None,
evidence ['dist 0.2m']. NRHP point [-75.50128869599996, 39.211262334000025] (never the anchor).
Anchor = footprint ring vertex-mean (-75.50123675, 39.2112535), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.0 m, total 9.3 m. Main eave 6.0/ridge 8.8 m, chimney 9.3 m from Photo 1 (5-bay 2-story, raised foundation); low 2-story rear wing eave 4.6/ridge 6.6. Overture height 6.97 m sits between eave and ridge, consistent.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched openings.

## Uncertainties

Rear-wing identity is by position/size only (unnamed candidate); wing length modelled to its footprint, porch on facade inset from footprint west edge; unseen gable/rear openings follow bay rhythm; outbuildings excluded.

## Judge reviews

# Judge KJ14 — 84000269

Final scores: 3.5/4.0/3.5/4.0/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Main gable roof is too steep/tall versus Photo 1 and the rear wing's long elevation is nearly blank; contributing outbuildings are not modelled.
footprintProblem: unsure-match

Identity: moderate-high for dwelling — unnamed footprint 0.2 m from NRHP point, clean 5-bay rectangle, form matches Photo 1; rear wing is a second unnamed footprint identified only by position/size, hence unsure-match for the wing. Massing/roof 3.5: 2-story ell with low 2-story rear wing and raised foundation correct, roof pitch exaggerated. Openings/bays 4.0: 5-bay centre-hall facade, centre door, ground-floor pale shutters, gable-end and wing windows follow text/photo. Features 3.5: centre porch with columns/steps, both main chimneys, rear stack and cornice band present; porch roof/detail plain. Materials/color 4.0: brick/Flemish facade palette, pale shutters and light-grey metal roof correct. Footprint fit 3.5: main rectangle excellent, wing footprint plausible but unverified. Independent judge KJ14, did not sculpt; rendered candidate.gltf and compared with cache-K10 nomination text/photos; outbuildings excluded by sculptor scope noted, not counted as wrong identity.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
