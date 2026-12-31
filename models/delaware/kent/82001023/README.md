---
nrhp_ref: '82001023'
name: Byrd's AME Church
state: delaware
county: kent
city: Clayton
address: Smyrna Ave.
gers_id: 3ea3da8d-e140-4245-8f65-092105c247fe
overture_version: 2
status: finished
lon: -75.62682401428572
lat: 39.292379257142855
eave_height_m: 4.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001023
anchor:
  lon: -75.62682401428572
  lat: 39.292379257142855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c7dd7b131ee852c09ff6a5c86ba5434032ab77b81de852c0d65757056aa54340a40dd1321ce852c07c3a68c06aa54340df50f86c1de852c0312e0bdc70a5434085a39a481fe852c079e008f76fa54340df9277691ee852c08d8bb49e6ba54340c7dd7b131ee852c09ff6a5c86ba54340
  bbox:
  - -75.6269094
  - 39.292298
  - -75.6267211
  - 39.2925067
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 8cef21f3-8062-4999-8e89-2f3534248f0f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001023 — Byrd's AME Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Byrd's AME Church (Smyrna Ave., Clayton). Evidence: NPS Text Sec.7 + Photos 1-6 viewed (SE oblique, entry tower south, NW oblique kitchen wing; interiors). 1894 small frame clapboard Queen Anne church facing south: tall broad front-facing gable, picturesque offset entry tower with shaped-shingle band, steep tent-on-hip roof (finial missing), double entry doors + 2-light transom, three narrow 1/1 front windows segmental-arched, three 2/2 east side, west two bays behind tower, lower-pitched 1958 kitchen wing rear surrounding beveled apse. MATCH top exact-name point-in-footprint score 115 dist 0 area 210.4. Frame u ENE, v NNW; front south v=-8.87, rear v=12.76, u -3.72..6.52 (SW notch at tower side). Anchor unverified.

Identity confidence: confident - exact name, point-in-footprint, score 115. Chosen GERS 3ea3da8d-e140-4245-8f65-092105c247fe v2,
score 115.0, dist 0.0 m, area 210.4 m2,
Overture height 4.3662919998168945, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Byrd's AME Church",
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Byrd's AME Church'"]. NRHP point [-75.62675956399994, 39.29238383200004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.62682401428572, 39.292379257142855), unverified.
No Mapillary used; NPS photos sufficient. Cache: cache-K5 (Text/Photos PDFs, extracted text, photo sheets).

Form modelled: white clapboard front-gable church, offset SW entry tower with tent roof, lower rear kitchen wing.
Footprint problem: 210m2 L-outline includes kitchen wing; tower not separately outlined, placed at SW front corner within footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/chimneys/porches as documented; lettering not modelled.

Heights: eave 4.4 m, total 10.2 m. Nave eave 4.4/ridge 8.4m, tower tent top 10.2m from Photos 1,3 proportions; Overture height 4.37m is eave-level, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

- 210m2 L-outline includes kitchen wing; tower not separately outlined, placed at SW front corner within footprint.
- Anchor unverified; heights from photo proportions, not measured.
- Judge review pending (held).

## Judge reviews

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Kitchen wing is a full-width steep gable block wider than the sanctuary, where photos show a much lower-pitched rear wing; tower finial stub added though nomination says finial missing.
footprintProblem: none
Judge KJ9, separate critical judge (did not sculpt). Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Identity: confident — exact name "Byrd's AME Church", point-in-footprint, score 115; L-outline (210 m2) matches sanctuary + rear kitchen wing, tower placed at SW front corner within footprint, model offset only ~0.35 m from outline. Massing: tall front-facing gable, offset entry tower with steep tent roof and shingle band, lower rear wing all read correctly against Photos 1/3/6, though kitchen roof pitch/width is overdone and sanctuary ridge is a touch low vs the steep photo gable. Openings: three narrow segmental-arch front windows, three east 2/2, two west bays, double doors + two-light transom all per Section 7; front windows cluster east of tower. Features: shingle band, steps, kitchen chimney present; battered tower wall/diagonal infill and sawn transom spandrels not modelled, finial stub contradicts text. Materials: clapboard texture, near-white walls (slightly beige), dark roof correct. Regularity/silhouette: windows regular, no regression; silhouette recognisable as the church. Pass bar met exactly (mean 3.50, none <3, footprint 3.5).
