---
nrhp_ref: '82002324'
name: Ivyside Farm
state: delaware
county: new_castle
city: Claymont
address: 1301 Naaman's Rd.
gers_id: 09ffc87a-8755-4497-9170-a66c7ce4507c
overture_version: 2
status: finished
lon: -75.47689950714286
lat: 39.821261764285715
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002324
anchor:
  lon: -75.47689950714286
  lat: 39.821261764285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000ea31db5f87de52c0613d491520e943409d94939a87de52c00ee9013d1ee943402695df5886de52c05c5837de1de9434032e4d87a86de52c0aae111cb1ce9434098dd938785de52c03f45c4831ce943406e30d46185de52c0b52d6fb31de94340f9a985ed82de52c0cd89e2fa1ce943409412279c82de52c01fc484871fe94340754f68a384de52c0f0f7302020e94340937f1c8384de52c06cb7b82121e9434098f49c9985de52c0660eee7321e943405c6622b685de52c04380c28f20e9434098c3ee3b86de52c096ac2fb720e94340bb54b65986de52c0e4631cc81fe94340ea31db5f87de52c0613d491520e94340
  bbox:
  - -75.4770266
  - 39.8211827
  - -75.4767218
  - 39.8213334
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 82002324 — Ivyside Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, status held pending judge.

## Evidence

Three sections: earliest "two-bay, two-and-a-half story, gable roofed, single-pile ... uncoursed Brandywine granite" facing south, one dormer, greenhouse replacing porch; 1853 block "two-story, three-bay, side-hall, double pile ... uncoursed Brandywine granite", gable asphalt-shingle roof, boxed cornice/eave returns, linked interior chimney, paired dormers, quarter-round gable windows, shuttered six-over-six, sidelight/transom entrance; 1907 two-story shingle section + west frame kitchen addition, screened shed porch north. Photos 1-3 viewed: stone main block with dormers/shutters, early stone section, white frame addition, greenhouse. Ancillary barn/carriage/corncrib/chicken house not in footprint, not modelled.

## Match decision

Top candidate accepted: exact name, score 51.0, dist 14.0 m. Stepped footprint matches three attached sections + greenhouse/porch lobes. Chosen GERS 09ffc87a-8755-4497-9170-a66c7ce4507c v2, score 51.0, dist 14.0 m, area 249.1 m2, Overture height 6.115176677703857, name 'Ivyside Farm', evidence ['dist 14.0m', "name-sim 1.00 'Ivyside Farm'"]. NRHP point [-75.47708769399998, 39.82111587800006] (never the anchor). Anchor = footprint ring vertex-mean (-75.47689950714286, 39.821261764285715), unverified. No Mapillary used; NPS photos sufficient.

Identity confidence: confident (exact/near-exact Overture name + footprint form agreement) unless footprint problem noted above.

## Model / stages / heights

Form modelled: 1853 granite main block (east), early granite section (center) with greenhouse, 1907 frame/shingle west addition, north screened porch; gable roofs, dormers, shutters implied by trim bands, chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands, chimneys/dormers/porches as documented; lettering not modelled.

Heights: 1853 main block eave 6.8 m, ridge 9.8 m; early section lower; Overture height 6.12 m near eave.
Uncertainties: Main entrance placed on south long facade per photos (text says block faces east — orientation uncertainty flagged); section splits read from footprint steps. Unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge review — 82002324 (NJ17, separate critical judge)

Final scores: 3.5/3.5/3.0/3.5/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Documented shutters and quarter-round gable windows are missing/rectangular, and the 1907 shingle and frame sections merge into one pale block.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-NC16; wall material has no baseColorFactor (texture only), so texture average colour was checked against the sculpt WALL palette, with roof/trim/accent baseColorFactors as noted.

Identity: confident — exact Overture name 'Ivyside Farm' and stepped footprint matches the three attached sections plus greenhouse/porch lobes; ancillary farm buildings outside footprint not modelled. Massing/openings: 1853 granite main block with paired dormers and three-bay south facade per photos, lower early granite section with single dormer and greenhouse, west addition and north screened porch; orientation uncertainty (text says 1853 block faces east) remains. Features deducted for absent shutters, single rectangular attic window instead of paired quarter-round gable windows, and solid dark greenhouse. Materials: ashlar texture avg (0.48,0.44,0.40) uncoursed granite and dark asphalt-shingle roof fit; cream trim (0.88,0.83,0.72) suits white frame but not the shingle-sided 1907 section.
