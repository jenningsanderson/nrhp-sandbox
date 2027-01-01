---
nrhp_ref: '72001060'
name: Apache State Bank
state: oklahoma
county: caddo
city: Apache
address: Evans and Coblake
gers_id: 0040bac1-1b0d-477e-9c3c-9bbdca5ef3a3
overture_version: 1
status: finished
held_reason: null
lon: -98.3660772
lat: 34.89313382
eave_height_m: 7.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001060
sculpt: sculpt.py
anchor:
  lon: -98.3660772
  lat: 34.89313382
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000005744a8ad6c9758c0af777fbc57724140cd3d247c6f9758c0982144e8567241404abec8ba6e9758c06ccf2c0950724140507e9c7a6e9758c01af1aec44d724140db8420ac6b9758c03147ea984e7241405744a8ad6c9758c0af777fbc57724140
  bbox:
  - -98.3661795
  - 34.8929983
  - -98.3659468
  - 34.8933025
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 72001060 — Apache State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1901-02 Apache State Bank, two-story 50x100ft yellowish-brown sandstone corner bank at SW corner of Evans/Coblake, corner entrance under cut-stone BANK slab, corbel to conical corner tower/turret at NE corner with round bay windows below, ornamental cornice on street sides (rooftop railing gone by nomination), arched openings both floors on east long facade and north short facade, store entrances wrapping ground floor. Photos 1-3 viewed (NE view, turret detail, lightning-damaged SW corner).

## Match decision

Chosen GERS `0040bac1-1b0d-477e-9c3c-9bbdca5ef3a3` v1, score 90.0, dist 0.0 m,
area 498.0 m², sources OpenStreetMap, margin 53.4.
score 90.0 point-in-footprint (OSM), margin 53.4; outline 15.9x32.3m vs documented 50x100ft (15.2x30.5m), long axis N-S, turret NE corner.
Anchor = footprint ring vertex-mean (-98.3660772, 34.89313382), never the NRHP point
(-98.36611779299994, 34.89316907400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 6.5°,
   u -7.5..7.7 m, v -13.5..17.0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, awnings/porch/turret/signage as documented;
   lettering not modelled.

Heights eave 7.6 m / total 12.0 m from nomination description and
photo proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient (for 100002874, photos embedded in Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 72001060 Apache State Bank
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-3 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3.5/3.5/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: ornamental cornice and BANK slab lettering simplified; roof plane dark/plain vs stone bank photo.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 50x100ft sandstone block, NE conical turret with round bays, arched openings both floors/street facades fit footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: turret/finial silhouette correct; arched windows regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
