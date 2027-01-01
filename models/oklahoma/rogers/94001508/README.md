---
nrhp_ref: '94001508'
name: Rogers, Will, Hotel
state: oklahoma
county: rogers
city: Claremore
address: 524 W. Will Rogers Blvd.
gers_id: 32972b47-3dad-4ca7-9583-7f068e4a0f42
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.61519846
lat: 36.31267242
eave_height_m: 18.0
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001508
sculpt: sculpt.py
anchor:
  lon: -95.61519846
  lat: 36.31267242
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000009e712bce62e757c0d00e13680b2842400111871167e757c0b71cf9cd0e284240cac0a6736ae757c01045dcf7032842405a6a18995be757c00ac7e2edf727424091baf83658e757c0b142db7b02284240e4816d695ae757c0a560d740042842408ada47b85ae757c07b9faa42032842400d2c91555be757c0da5f2cc20328424001c3f2e75be757c0522635b401284240fafce6b45de757c07b71981e032842402a6d16d45ce757c02c9ace4e06284240ee9348475ee757c08b12995e072842402ff603c35ee757c0cdd94ccf05284240e6b397c860e757c055b71f95072842404caab69b60e757c01f14ef5b0828424069780ec061e757c049d51b5a0928424045e4aa6862e757c08b40ab82072842402036a2c563e757c07fa65eb7082842409e712bce62e757c0d00e13680b284240
  bbox:
  - -95.6158723
  - 36.3122537
  - -95.6147592
  - 36.3129518
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001508 — Rogers, Will, Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; merged whole-block footprint. No judge scores claimed; awaiting independent judge.

## Evidence

Will Rogers Hotel, generally rectangular 84x135ft, basement, irregular 3-6 stories, flat concrete/asphalt roof, red brick with buff-brick/terra-cotta/stucco SW+NW faces, 1/1 windows grouped, wide buff cornice, storefronts, corner tower element in photos p1/p3.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `32972b47-3dad-4ca7-9583-7f068e4a0f42` v2, score 90.0, dist 0.0 m,
area 3366.4 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
score90 point-in area3366; whole-block merged footprint vs ~1050m2 hotel, merged flagged, model massing scaled to footprint.
Anchor = footprint ring vertex-mean (-95.61519846, 36.31267242), never the NRHP point
(-95.61558944699999, 36.31274320800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 90.99×43.09 m block on footprint axes
   (u at -24.6°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged: merged whole-block footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 18.0 m / total 19.2 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
