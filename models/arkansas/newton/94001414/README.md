---
nrhp_ref: '94001414'
name: Newton County Jail
state: arkansas
county: newton
city: Jasper
address: Jct. of Spring and Elm Sts.
gers_id: 45bb159a-11d6-4639-b9f5-28a320644db2
overture_version: 4
status: finished
held_reason: null
lon: -93.186708
lat: 36.0088203
eave_height_m: 7.4
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001414
sculpt: sculpt.py
anchor:
  lon: -93.186708
  lat: 36.0088203
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000049e30632f14b57c0070cedf71f014240550152f6f14b57c05f8dfd76230142403c180c09f34b57c012dc48d9220142402b7f08bbf24b57c0908d9b7521014240ca11d7d6f44b57c00768114020014240d08c8f60f44b57c03235ae241e01424049e30632f14b57c0070cedf71f014240
  bbox:
  - -93.1868188
  - 36.0087324
  - -93.1865964
  - 36.0088948
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001414 — Newton County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

1902-03 two-storey stone masonry jail, native Ozark tradition with minimal Italianate influence, rough-hewn stone, flat built-up tar roof behind stone parapet, continuous stone foundation, two stone chimneys behind parapet, raised stone orbs/balls at cornice corners, dentil cornice frieze, projecting watertable at first-storey floor level. West/front: central single-leaf entrance via low stone steps, two rectangular 2/2 windows with security bars symmetrically placed, second storey single central arched opening with paired windows, arched transom, stone lintel and central keystone. North: two windows each floor flanking chimney. South: single window each floor west of chimney, second-floor window, first-floor entrance. East obscured by later single-story concrete-block addition. Section 7 text read; Photos PDF placeholder.

## Match decision

Chosen score 39.7, dist 0.3 m, area 171 m2, margin 15.1 over 77 m2 neighbour; sheriff-office candidate rejected by name/dist. Irregular footprint includes east addition; main block modelled 17x11 m in footprint frame with lower east addition, complex flagged.
Chosen GERS `45bb159a-11d6-4639-b9f5-28a320644db2` v4, score 39.7, dist 0.3 m,
area 171 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-93.1867080, 36.0088203), never the NRHP point
(-93.18681728499996, 36.00878565700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.0×11.0 m frame (u at 19.4°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 7.4 m / total 7.9 m. Eave 7.4 m/parapet 7.9 m from two-storey form; Overture height 4.85 m appears low and was not used.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - newton/94001414

Scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: footprint includes the later single-storey east concrete-block addition (complex) and north/south window rhythms are modelled identically where text differentiates them
footprintProblem: complex

Massing/roof: two-storey stone block, flat roof behind parapet, lower east addition - correct. Openings: west central entrance, two barred 2/2 windows, central arched paired opening above with keystone arch; side windows/chimney rhythm present. Features: dentil cornice band, watertable band, raised stone orbs at cornice corners, two stone chimneys behind parapet, steps - all documented details present. Materials: rough-hewn Ozark stone texture, tar roof. Footprint: score 39.7, 0.3 m, sheriff-office candidate rightly rejected; polygon includes addition so fit is complex but modelled honestly. Regression/detail: windows regular, orbs/chimneys silhouette correct, no invented signage.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
