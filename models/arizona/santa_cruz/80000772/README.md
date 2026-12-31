---
nrhp_ref: '80000772'
name: Old Nogales City Hall and Fire Station
state: arizona
county: santa_cruz
city: Nogales
address: 223 Grand Ave.
gers_id: 80d86a68-31b9-4648-93f4-b0f42400dc53
overture_version: 1
status: held
held_reason: identity reassigned to wedge footprint by shape/orientation; nearest
  rectangle rejected
lon: -110.9411277
lat: 31.33425474
eave_height_m: 7.4
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000772.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000772.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000772
sculpt: sculpt.py
anchor:
  lon: -110.9411277
  lat: 31.33425474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000179f02603cbc5bc0dedf450488553f40db8651103cbc5bc043ed6de987553f402ffb75a73bbc5bc08af557d988553f40db8651103cbc5bc0194ee3288a553f4017b9a7ab3bbc5bc018d2e1218c553f40dcba9ba73abc5bc0db0f1da78d553f409085e81038bc5bc0fece9b2f9b553f4030630ad638bc5bc08cdf6f0f9d553f4000c5c89239bc5bc0cd72d9e89c553f40f4160fef39bc5bc08ccb02379c553f40ee258dd13abc5bc0dbd0de2a99553f40b8ca13083bbc5bc082b9275998553f400b2593533bbc5bc06b49473998553f404d1421753bbc5bc05f8720bd97553f40996379573dbc5bc0033ba35291553f40edd79dee3cbc5bc08cc2894391553f40c901bb9a3cbc5bc009e46d0091553f40c901bb9a3cbc5bc05f2283818c553f4016855d143dbc5bc0a8dab80f8a553f409a7d1ea33cbc5bc0a80e03a788553f40179f02603cbc5bc0dedf450488553f40
  bbox:
  - -110.941244
  - 31.3341051
  - -110.940922
  - 31.3344278
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: identity reassigned to wedge footprint by shape/orientation; nearest
    rectangle rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000772 — Old Nogales City Hall and Fire Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text Section 7 + Photos 1,2,3,4,6 viewed. 1914 Henry Jaastad 2-story Mission Revival city hall/fire station, wedge plan narrowing 52ft north facade to 28ft south, east facade 105ft west 121ft, brick with concrete stucco, metal-tile roof gabled north/hipped south flattened ridge, curvilinear gables mid-east (trefoil) and mid-west (quatrefoil) and broad north, exposed rafters, arcaded first story, 14 tripart second-story windows, west french doors to chain-supported iron balcony, square SW clock tower with octagonal vented base, saucer dome, finial/globe, four 4ft clock faces, single chimney.

## Match decision

Chosen GERS `80d86a68-31b9-4648-93f4-b0f42400dc53` v1, score 3.5, dist 36.5 m,
area 442.3 m², sources OpenStreetMap. identity_held reassignment: nearest 466ed0a1 (429m2 rectangle 24.6x17.5m, score20.0 dist20.0m) explicitly rejected on shape/orientation (adjoining commercial row); chosen 80d86a68 score3.5 dist36.5m area442.3m2 is the irregular wedge 40m NE-SW with south tower bump, matching documented 105-121ft facades and ~420m2 wedge area. Openings on modelled wedge walls only.
Anchor = footprint ring vertex-mean (-110.94112770, 31.33425474), never the NRHP point
(-110.94125166699996, 31.334687987000052).

## Model / stages / palette / heights

1. Massing: wedge prism mass + SW clock tower, flattened-ridge roof mass.
2. Openings/features: arcaded ground floor and tripart upper windows on east/west wedge walls, tower arched doors.
3. Refinement: curvilinear mid gables with disc vents, balcony+rail, dome/clock discs/finial, chimney.
5. Fix round (stage-5): plain-box gables replaced by smooth curvilinear Mission gable profiles (east trefoil, west quatrefoil vents as discs); tower cone replaced by saucer dome and clock discs added on all four tower faces. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-16,24] v[-7.5,8] m, u at 56.6°),
not on the full footprint bounding box. Heights eave 7.4 m / total 14.5 m:
Eave 7.4m two-story, main roof 9.2m, tower total 14.5m from photo proportion; no Overture height. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 80000772 (independent, az2-0 Santa Cruz)

Scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: curvilinear Mission gables are flattened into plain boxes and the clock tower saucer dome/clock faces are only a cone with one disc
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-80000772.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Wedge massing, arcaded ground floor (7 east + 4 west arches), upper window rhythm, balcony slab/rail and SW tower position are convincing and the wedge footprint matches documented narrowing plan. Tripart window subdivision, balcony chains/French doors, trefoil/quatrefoil vents and four clock faces are missing; red roof is more tile-like than documented metal tile. Detail check: finial present, no spire/statue confusion.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: red tile-like roof and simplified tripart/balcony-chain detail remain, but no category falls below the bar
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Curvilinear Mission gables with trefoil/quatrefoil disc vents, saucer dome and four clock discs now present vs stage-3 plain boxes/cone. Wedge massing, arcaded ground floor, upper rhythm, balcony and SW tower match evidence; footprint wedge fit convincing.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
