---
nrhp_ref: '84002934'
name: Opera Block
state: oklahoma
county: adair
city: Westville
address: Main St.
gers_id: b3148f18-e213-4f60-8937-f6e7c4168ac2
overture_version: 4
status: finished
held_reason: null
lon: -94.56819038
lat: 35.99331898
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002934.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002934.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002934
sculpt: sculpt.py
anchor:
  lon: -94.56819038
  lat: 35.99331898
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a8ab3b165ba457c0353c629923ff41400167ce9f5ba457c062388da328ff4140cffe9b7260a457c06fa4c74a27ff4140764309e95fa457c042a89c4022ff4140a8ab3b165ba457c0353c629923ff4140
  bbox:
  - -94.5683867
  - 35.9932328
  - -94.5680595
  - 35.9934277
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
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

# 84002934 — Opera Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + 2 photos viewed: ca.1911-12 large two-story buff+red brick Plains Commercial Opera Block, buff brick pilasters with capitals divide front into five bays (upper windows 3/3/4/2/1 per bay), blind rectangular arcading in stepped parapet, brick string course, ground 3 storefronts with display windows/clerestories, north storefront cutaway corner angled entry with sidelights/transom, round-arch entablature inscribed Opera House Block (lettering not modelled), side stepped roofline blind arcading six pilaster strips, corbelled buff water table between stories, 2nd floor opera house. Long front modelled on north (+v, Main St) per photos; text east/north labels vs footprint axes flagged.

## Match decision

Chosen GERS `b3148f18-e213-4f60-8937-f6e7c4168ac2` v4, score 90.0, dist 0.0 m,
area 464.2 m², sources Microsoft ML Buildings. score 90 point-in-footprint, margin 65; 26.9x17.4m. Buffington Hotel footprint rejected here (neighbouring ref 84002929).
Anchor = footprint ring vertex-mean (-94.56819038, 35.99331898), never the NRHP point
(-94.56820864299999, 35.99327812100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 9.7°,
   u -16.2..10.8 m, v -6.9..10.4 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): prouder five-bay pilasters with capitals/bases, proud blind arcading, storefront clerestories/bulkheads/entries, side pilaster strips. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 8.2 m / total 9.4 m from nomination form and photo
proportion. Palette WALL [0.58, 0.34, 0.26, 1] / ROOF [0.38, 0.35, 0.33, 1] / ACCENT [0.85, 0.78, 0.64, 1],
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84002934 Opera Block
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/3/3/4.5 = 3.20
Verdict: HELD
Largest discrepancy: facade orientation reconciled from photos vs text; five-bay pilaster front with 3/3/4/2/1 upper windows and storefronts barely read in render, blind arcading weak.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Buff/red brick two-story block, stepped parapet, string course and footprint exact; lettering absent. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: stepped parapet present; window regularity to verify on front elevation; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3.5/3.5/3/4.5 = 3.50
Verdict: PASS
Largest discrepancy: five-bay pilaster front/blind arcading/storefronts now read; orientation reconciled from photos.
footprintProblem: none
