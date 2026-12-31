---
nrhp_ref: '82001029'
name: Young, William, House
state: delaware
county: new_castle
city: Rockland
address: E of Rockland on SR 228
gers_id: 2da8940f-cf58-4957-b758-be0616e73e85
overture_version: 2
status: finished
lon: -75.564571175
lat: 39.7946726375
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001029
anchor:
  lon: -75.564571175
  lat: 39.7946726375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b304be4722e452c0dd611399b9e5434005cc327a24e452c0f0c407d1b5e54340e88aadfb22e452c0632afd84b3e5434096c338c920e452c04fc7084db7e5434025f14d2e21e452c03d4272d7b7e5434061b0766f20e452c08fde701fb9e543408a5a9a5b21e452c06bd44334bae543400cace3f821e452c0fb4cac42b9e54340b304be4722e452c0dd611399b9e54340
  bbox:
  - -75.5647264
  - 39.794541
  - -75.5644797
  - 39.794745
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 82001029 — Young, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, status held pending judge.

## Evidence

"Measuring 50 f by 34 f, with a 26' by 28' kitchen ell to the north, the house is five bays, two stories, with a hipped roof plus a full cellar and a full attic"; whitewashed masonry; front/rear same, center door with fanlight/sidelights; six-over-nine windows; "two clapboard dormers"; "wood-shingled roof is topped ... flat, metal-covered widow's walk measuring 11' by 26'"; large brick chimneys at north/south edges of walk; east porch square columns (20th c.). Photos 1-3 viewed: whitewashed block, hip roof, dormers, low kitchen ell, columned porch.

## Match decision

Top candidate accepted: name 'William Young House', score 52.6, dist 4.5 m. Footprint main block 17.7x11.0 m vs text 50x34 ft (15.2x10.4 m) plus ell lobe — good agreement. Chosen GERS 2da8940f-cf58-4957-b758-be0616e73e85 v2, score 52.6, dist 4.5 m, area 223.5 m2, Overture height 7.198189735412598, name 'William Young House', evidence ['dist 4.5m', "name-sim 0.68 'William Young House'"]. NRHP point [-75.56471767299996, 39.794547462000025] (never the anchor). Anchor = footprint ring vertex-mean (-75.564571175, 39.7946726375), unverified. No Mapillary used; NPS photos sufficient.

Identity confidence: confident (exact/near-exact Overture name + footprint form agreement) unless footprint problem noted above.

## Model / stages / heights

Form modelled: Five-bay whitewashed main block, hipped wood-shingle roof truncated at widow's walk, two dormers, paired large chimneys, center doors both facades, columned porch, low kitchen ell.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands, chimneys/dormers/porches as documented; lettering not modelled.

Heights: Two stories + attic: eave 7.2 m, widow's-walk deck 10.2 m, chimneys 10.6 m; Overture height 7.20 m matches eave.
Uncertainties: Ell roof form approximated from photo 2; porch on SE facade; widow's-walk railing not extant, omitted. Unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge review — 82001029 (NJ17, separate critical judge)

Final scores: 4.0/4.0/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Main block is ~17.7 m long vs documented 50 ft (15.2 m) while the kitchen ell is undersized vs 26x28 ft, and rear dormers are invented.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-NC16; wall material has no baseColorFactor (texture only), so texture average colour was checked against the sculpt WALL palette, with roof/trim/accent baseColorFactors as noted.

Identity: confident — Overture name 'William Young House', 4.5 m, footprint main block plus ell lobe agrees in form with text/photos. Massing/openings: five-bay two-storey whitewashed block, identical front/rear centre doors, regular six-over-nine bays with cellar windows, hipped roof truncated at the 11x26 ft widow's walk, dormers over bays 2 and 4, and columned east porch; deducted for a second invented dormer pair on the rear slope (text/photos support two dormers) and the pale garret box over the ell. Materials: stucco texture avg (0.82,0.79,0.72) whitewash and brown wood-shingle roof (0.42,0.36,0.30) fit, but the large four-flue chimneys use wall material instead of brick. Footprint form right, proportions off as noted.
