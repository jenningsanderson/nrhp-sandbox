---
nrhp_ref: '06000145'
name: Foord & Massey Furniture Company Building
state: delaware
county: new_castle
city: Wilmington
address: 701 N. Shipley St.
gers_id: d08feb89-5417-4ead-a71b-032e29ed553f
overture_version: 2
status: finished
lon: -75.55045425
lat: 39.743108925
eave_height_m: 18.0
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000145
anchor:
  lon: -75.55045425
  lat: 39.743108925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000058d647f13be352c0302306cb22df4340e0e12cdb3de352c0bba8273d1ddf4340c5c3205539e352c00bf6baa019df4340ba35447037e352c049b9fb1c1fdf434058d647f13be352c0302306cb22df4340
  bbox:
  - -75.5506504
  - 39.7429696
  - -75.5502587
  - 39.7432493
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 06000145 — Foord & Massey Furniture Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: 5-storey brown brick flat roof, south 5 bays/east 4/west 6, grouped 4-light windows, pilasters, battlement parapet with lozenges, segmental-arch top floor, 2 penthouses. SE-corner photo viewed.

Identity confidence: high (exact name + bay/dimension convergence; NRHP point displaced). Chosen GERS d08feb89-5417-4ead-a71b-032e29ed553f v2,
score 23.3, dist 243.9 m, area 568.0 m2,
Overture height 13.225056648254395, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Foord & Massey Furniture Co. Building",
evidence ["name-sim 0.93 'Foord & Massey Furniture Co. Building'"]. NRHP point [-75.55090360899999, 39.74543697000007] (never the anchor).
Match decision: REASSIGNED to exact-name d08feb89-5417-4ead-a71b-032e29ed553f v2 (score 23.3, dist 243.9 m from displaced NRHP point, 568.0 m2, 26.6x21.3 m). Top 2856 m2 merged candidate at displaced point rejected.
Anchor = footprint ring vertex-mean (-75.55045425, 39.743108925), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/parapets/chimneys/porches as documented; lettering not modelled.

Heights: eave 18.0 m, total 19.2 m. 5 storeys warehouse/showroom: eave 18.0 m, battlement parapet 19.2 m, roof penthouses above (Sec.7 + Photos); Overture height 13.23 m below 5-storey proportion, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge — 06000145 (New Castle tranche NJ1, independent judge, did not sculpt)

Final scores: 3.5/3/3.5/3.5/4 = 3.5
Verdict: PASS
Largest discrepancy: Grouped four-light bay windows are single solid dark slabs with no mullions, and diamond lozenges are modelled only on the south elevation, not the east.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC1) and candidate.gltf render in judge-scratch-NJ1/06000145.png. Note: flat renderer shows textured walls as tan and painter-sort artifacts on large roof triangles; materials judged from sculpt.py palette/texture, geometry from render + code.

Justification: Massing: 5-storey rectangular flat-roof block with two roof penthouses matches Sec.7 and SE-corner photos; height/proportions credible. Openings: south 5 bays, east 4, west 6, segmental-arch top floor, boarded ground storefronts and blank north elevation are correct in rhythm, but each grouped bay is one wide dark unit and west bays are squeezed onto the 4-bay-length side. Features: full-height pilasters, battlement merlons at pilasters, terra-cotta bands and penthouses present; east lozenges/imposts missing. Materials: brown brick with terra-cotta/limestone trim matches. Footprint: exact-name 26.6x21.3 m rectangle fits 5-bay south x 4-bay east; merged candidate at displaced NRHP point rightly rejected.

Identity confidence: high — exact Overture name and bay/dimension convergence despite NRHP point displaced ~244 m.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
