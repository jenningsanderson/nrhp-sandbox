---
nrhp_ref: '85001854'
name: Harrison, Sen. James A., House
state: arizona
county: santa_cruz
city: Nogales
address: 449 Morley
gers_id: fd499b06-40f3-4b3f-abc8-fefb34412b6d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93667827
lat: 31.33816712
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001854.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001854.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001854
sculpt: sculpt.py
anchor:
  lon: -110.93667827
  lat: 31.33816712
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f645930f1bb5bc04a157b1e92563f40cb31b495f2bb5bc0b948ebb996563f40d1eb4fe2f3bb5bc04a157b1e92563f40ef7d607df2bb5bc00561b8848d563f401f645930f1bb5bc04a157b1e92563f40
  bbox:
  - -110.9367605
  - 31.3380969
  - -110.936596
  - 31.3382374
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001854 — Harrison, Sen. James A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1915 Sen. James A. Harrison House, best preserved 2-story Bungalow in Nogales, tufa-stone coursed ashlar, high-pitch gable asphalt shingle, exposed rafters with purlins, offset entry wood door sidelights/toplight, 1/1 wood double-hung, photo shows front dormer gables, bay windows both floors, stone chimney; 30x60 slump-block rear addition noted, not modelled.

## Match decision

Chosen GERS `fd499b06-40f3-4b3f-abc8-fefb34412b6d` v1, score 37.9, dist 2.1 m,
area 121.5 m², sources OpenStreetMap. identity_held near-tie: chosen fd499b06 score37.9 dist2.1m area121.5m2 nearest fragment; rival fragments b37a36fc/d8e2ba60/2732fdb3 (148-161m2, 4-9m) are addition/neighbour masses, rejected for primary. Modelled block is the chosen footprint rectangle, openings on its walls only.
Anchor = footprint ring vertex-mean (-110.93667827, 31.33816712), never the NRHP point
(-110.93672931599997, 31.338114449000045).

## Model / stages / palette / heights

1. Massing: stone block, high-pitch front gable roof.
2. Openings/features: offset entry, bay windows front, side windows, dormer windows.
3. Refinement: front/side dormers, chimney, rafter eave band, steps.
5. Fix round (stage-5): front rebuilt toward photo: bay window now projects through both storeys with hip cap and windows on the bay face, offset entry gains sidelights/toplight, rafter tails added; dormers retained regular over the front. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-5.6,5.6] v[-5.4,5.4] m, u at -44°),
not on the full footprint bounding box. Heights eave 6.2 m / total 9.4 m:
Eave 6.2m two-story, high gable total 9.4m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001854 (independent, az2-0 Santa Cruz)

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: near-square stone block and dormer/bay placement do not convincingly reproduce the two-storey bungalow front in the photo
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001854.png) and sculpt.py dimensions/openings; sculpt.py not edited.

High-pitch gable, tufa-stone colour, offset entry, bay windows, dormers, chimney and rafter band are attempted. Rear slump-block addition omitted as flagged, sidelights/toplight and purlins absent, and primary fragment was near-tied with rival masses. Detail check: dormers present and regular; no invented signage.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: near-square block on a near-tied fragment cluster still does not convincingly reproduce the two-storey bungalow front/dormer placement in the photo
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Two-storey projecting bay with hip cap, sidelights/toplight and rafter tails improve stage-3; high gable, tufa colour, dormers and chimney retained regular. Rear addition omitted as flagged; purlins absent.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
