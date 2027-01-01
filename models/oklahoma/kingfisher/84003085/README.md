---
nrhp_ref: '84003085'
name: Farmers and Merchants National Bank
state: oklahoma
county: kingfisher
city: Hennessey
address: 197 S. Main St.
gers_id: 4c56aaac-5969-4e4c-9023-f21ada7c0a83
overture_version: 1
status: finished
held_reason: null
lon: -97.89865395
lat: 36.10898925
eave_height_m: 8.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003085
sculpt: sculpt.py
anchor:
  lon: -97.89865395
  lat: 36.10898925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fff9c78c817958c0a0a696adf50d4240561c188a857958c0ca2544aff50d4240ebdbee8a857958c08b76700bf10d424094b99e8d817958c037781508f10d4240fff9c78c817958c0a0a696adf50d4240
  bbox:
  - -97.8987758
  - 36.1089182
  - -97.8985321
  - 36.1090602
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 84003085 — Farmers and Merchants National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1890 two-story four-bay bank, west ashlar facade, stucco red-brick other sides, common walls N/S, flat roof with stepped battlement parapets N/S, central metal/glass entrance + three copper-framed display windows + south second-storey door on first floor, small bracketed porch over main entrance, two Doric pilasters/columns full first-floor height, frieze inscription Farmers & Merchants Nat'l Bank (lettering not modelled), four 1/1 second-storey windows with ashlar lintels/sills, north side four 1/1 windows, rear east doors + fire stair + four 1/1 windows. Photo 1 front viewed.

## Match decision

Chosen GERS `4c56aaac-5969-4e4c-9023-f21ada7c0a83` v1, score 90.0, dist 0.0 m,
area 343.0 m², sources OpenStreetMap. score 90.0 point-in-footprint, dist 0.0m, area 343.0m2, margin 51.7 over adjacent common-wall neighbour (190.2m2, 1.7m); footprint 15.7m N-S facade x 21.9m deep, common-wall row fits nomination.
Anchor = footprint ring vertex-mean (-97.89865395, 36.10898925), never the NRHP point
(-97.89875659799998, 36.10904487800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.7×21.9 m block on footprint axes
   (u at 90°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, parapets, steps and
   documented features; lettering not modelled.

Eave 8.2m/total 8.7m (parapet) from two-story photo proportion; no Overture height. Palette WALL [0.72, 0.66, 0.57, 1], ROOF [0.38, 0.36, 0.34, 1],
texture ashlar. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 84003085 Farmers and Merchants National Bank
Independent judge (separate from sculptor, tranche ok1-4). Evidence: cache-ok1-4 nomination Text Section 7 + photo-1 (west facade); candidate.gltf rendered with pipeline/render_gltf_png.py (render shows rear/side; facade verified in sculpt.py against photo).
Scores: 4/4/3/3/4 = 3.6
Verdict: PASS
Largest discrepancy: signature frieze inscription 'Farmers & Merchants Nat'l Bank' is only a blank trim band (lettering not modelled), and all walls use ashlar tan though nomination says stucco red brick on non-facade sides.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story four-bay block, flat roof behind parapet with stepped corner battlements, common-wall footprint (point-in-footprint, score 90) all fit. Facade rhythm matches photo: four 1/1 upper windows, central entrance, three display windows, south door, two full-height Doric columns. Entrance canopy/brackets are documented in text though inconspicuous in photo; rear doors/fire stair and side windows present. Materials: ashlar facade correct, side/rear color not differentiated.
Regression/detail check: windows regular and evenly bayed, no overlap; silhouette flat parapet correct, no spurious dormers/chimneys; signage is the missing detail noted above.
