---
nrhp_ref: '100012038'
name: Mitchell-Biden House
state: delaware
county: new_castle
city: Newark
address: 228 North Star Road
gers_id: 0a8cdd69-ca25-4476-a9aa-886cb0ee192b
overture_version: 4
status: finished
lon: -75.72294072857143
lat: 39.758980457142854
eave_height_m: 6.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012038.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012038.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012038
anchor:
  lon: -75.72294072857143
  lat: 39.758980457142854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000062cb98a45ee52c0289cdd5a26e143401236977645ee52c095e8764023e1434079358af642ee52c0be95366623e143400d23731b43ee52c02c39382229e143407dec890945ee52c0d307dc0429e14340ddf4c2f844ee52c0f817416326e14340062cb98a45ee52c0289cdd5a26e14340
  bbox:
  - -75.7229945
  - 39.7588883
  - -75.7228371
  - 39.7590678
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012038 — Mitchell-Biden House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text/Photos PDFs not digitized (placeholder PNGs returned 2026-12-30). Delaware Division of Historical and Cultural Affairs (2025-08-18): 'The Mitchell Family built the first block of the dwelling circa 1823-1827 ... adding several stone additions' and 'stone house in Mill Creek Hundred'; listed 2025-07-28. Its front/aerial photos viewed: two-story five-bay pale stuccoed-stone front, black shutters, central door with brick steps, side-gable grey shingle roof, gable-end chimney, lower rear stone wing/sunroom additions.

Match decision: Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 229.2 m2. L footprint = main block (u-1.6..8.5, v-10..9.3) + rear west wing on south half (u-4.6..-1.6, v-10..0.5), consistent with aerial photo.
Identity confidence: confident (point-in-footprint; form from state photos, no NPS PDF yet). Chosen GERS 0a8cdd69-ca25-4476-a9aa-886cb0ee192b v4,
score 90.0, dist 0.0 m, area 229.2 m2,
Overture height 4.566712856292725, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.72291999999999, 39.75894000000005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.72294072857143, 39.758980457142854), unverified.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/shutters as documented; lettering not modelled.

Form: 2-story 5-bay stuccoed stone main block, side gable, black shutters, rear wing.
Heights: eave 6.0 m, total 10.0 m. Eave 6.0/ridge 9.2 m, chimney 10.0 m from front-photo proportions (two full stories); Overture height 4.57 m is below eave, not used.
Footprint problem: none; rear additions simplified to footprint wing.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 100012038 (Delaware New Castle tranche NJ4, wave 1)

Separate critical judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ4/ and compared against cached nomination text/photos (cache-NC4) and sculpt.py/README. Note the isometric renderer ignores textures and its painter sorting can hide far-side openings, so materials/openings were also checked in sculpt.py.

Final scores: 4.0/4.0/3.5/4.0/4.5 = 4.0
Verdict: PASS
Largest discrepancy: Entry steps rendered black accent rather than brick, and no door surround; NPS photos not digitized so front detail rests on state photos.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Massing: two-story side-gable main block plus lower rear wing matches the L footprint and state front/aerial photos; ridge/chimney heights plausible for two full stories. Openings: regular five-bay front with central door, aligned upper/lower windows and black shutters, gable-end windows both floors plus attic light; bay rhythm regular, no regression shapes. Features: shutters, entry platform and three chimneys present, but door surround absent and steps black not brick. Materials: pale stucco, grey shingle roof and black shutters match description. Footprint: point-in-footprint, L plan split consistent with aerial. Identity confidence: moderate-confident (point-in-footprint score 90; NPS Text/Photos placeholders, form from Delaware state photos as recorded).
