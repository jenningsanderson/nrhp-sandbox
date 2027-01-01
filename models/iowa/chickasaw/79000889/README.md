---
nrhp_ref: '79000889'
name: John Foley House
state: iowa
county: Chickasaw
city: New Hampton
address: 511 N. Locust St.
gers_id: 1b252152-1774-400b-ba03-004021681f13
status: held
held_reason: "Dark brick and wrap porch now read, but south porch is an awning-like roof with weak posts, bedmold cornice still understated; simplified rectangle outline omits polygonal bay, so bay/porch project beyond GERS outline."
footprint_problem: wrong-shape
lon: -92.31369685
lat: 43.0645466
eave_height_m: 8.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000889.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000889.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000889
  nomination_digitized: true
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: wrong-shape
  held_reason: "Dark brick and wrap porch now read, but south porch is an awning-like roof with weak posts, bedmold cornice still understated; simplified rectangle outline omits polygonal bay, so bay/porch project beyond GERS outline."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.31369685
  lat: 43.0645466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000629f008a111457c0a782401d45884540e38519bf151457c05456d3f544884540782ee7ad151457c0c18eff0241884540f747ce78111457c014bb6c2a41884540629f008a111457c0a782401d45884540
  bbox:
  - -92.3138273
  - 43.064484
  - -92.3135664
  - 43.0646092
publishable: false
---

# 79000889 - John Foley House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

Nomination Section 7 read: c.1875 Italianate, brick all-stretcher bond on rock-faced limestone foundation; main block two stories rectangular with two-story polygonal bay of unusual depth on south side; two-story rear (east) block slightly lower, one-story kitchen behind; wooden porch wraps west (front) and south, broken by bay, chamfered posts/bracketed cornice, enclosed vestibule before front door (left of front facade); 2/2 sash segmental arches with wooden keystone hoods; plate-glass bay window with leaded transom; cornice with gigantic enriched bedmold, low hipped roof to central deck; three chimneys survive. Photos viewed. Match: candidate 1b252152 point-in-footprint 280 m2. footprintProblem: outline is a simplified rectangle merging main/rear/kitchen/porch and omitting the polygonal bay; bay and porch modelled from Section 7 projecting beyond the rectangle.

Footprint: Overture 2026-12-16.0 GERS `1b252152-1774-400b-ba03-004021681f13` v4,
280.0 m2. Anchor is the footprint ring vertex-mean
(-92.31369685, 43.0645466), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination digitized at NPS pdfhost: true
(Text/Photos PDFs fetched cache-first and read/viewed).

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.80 (massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 2.5, footprint fit 2.5); footprint_problem: wrong-shape; status: held. Largest discrepancy: Walls pale tan vs dark brick Italianate; wrap porch (west+south, broken by polygonal bay) is token/flat, gigantic enriched bedmold cornice and central roof deck weak. Simplified rectangle outline omits polygonal bay, so bay/porch project beyond GERS outline. Fixes: Darken brick, build full wrap porch with chamfered posts/bracketed cornice and enclosed vestibule, deepen bedmold, segmental-arch hoods/keystones; note bay overflow vs footprint. Regression/detail: Sash rhythm broadly regular; three chimneys present; silhouette low hip correct but bay/porch detail under-modelled. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Darkened to dark brick (WALL 0.40/0.19/0.13, wall factor now written); full wrap porch west+south broken by polygonal bay — decks, roofs, bracketed cornice/frieze, heavier posts, enclosed vestibule with door at front entrance; deepened gigantic bedmold cornice with brackets, central roof deck flattened. Bay/porch still project beyond simplified rectangle outline (noted). Regression: segmental-arch windows regular; porch/bay/cornice silhouette checked. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.5); footprint_problem: wrong-shape; status: held; publishable: false. Prior mean 2.80 (+0.30). Largest discrepancy: Dark brick and wrap porch now read, but south porch is an awning-like roof with weak posts, bedmold cornice still understated; simplified rectangle outline omits polygonal bay, so bay/porch project beyond GERS outline. Fixes: Post/bracket south porch fully, deepen enriched bedmold, segmental-arch hoods/keystones; rematch or retain bay-overflow note. Regression/detail: Improved features/materials (+0.5/+1.0); segmental-arch windows regular, chimneys/roof deck correct. South-porch support is a remaining detail weakness, not a new regression. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
