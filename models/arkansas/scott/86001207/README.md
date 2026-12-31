---
nrhp_ref: '86001207'
name: Mount Pleasant Methodist Church
state: arkansas
county: scott
city: Waldron
address: AR 248
gers_id: 91e494e0-3965-4e76-9e99-9b206b94e5dd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.0242055
lat: 34.9229005
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001207
sculpt: sculpt.py
anchor:
  lon: -94.0242055
  lat: 34.9229005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b354281c8b8157c0dc943ce8237641402893bf208e8157c09aa5aec623764140287cb60e8e8157c00221a34d1f764140e8ddb3098b8157c0ae505a6e1f764140b354281c8b8157c0dc943ce823764140
  bbox:
  - -94.0242998
  - 34.9228303
  - -94.0241112
  - 34.9229708
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001207 — Mount Pleasant Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

1891 one-story rectangular frame church, cut fieldstone foundation, horizontal weatherboards, steep asphalt-shingle gable roof, plain trim/cornerboards. Front (north) projecting one-third-width narthex with central double door, single double-pane transom, gable roof; square bell tower projects from narthex, pierces front gable ridge, pyramid roof, simple finial, louvered vents below cornice on three sides, original cast-iron bell. Single 6/1 window each side of narthex; five symmetrically placed 6/1 windows on east and west elevations. Full rear shed addition 1964, low-pitched shed roof, novelty siding. Photo: front/side elevation viewed; Photos PDF placeholder.

## Match decision

Chosen score 90.0 point-in-footprint, area 254 m2, margin 72.5. Footprint 16.8x15.1 m is wider than the nave in photos (likely ML widening/merging); nave modelled 10.4 m wide centred in footprint, footprint_problem too-big flagged.
Chosen GERS `91e494e0-3965-4e76-9e99-9b206b94e5dd` v2, score 90.0, dist 0.0 m,
area 254 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.0242055, 34.9229005), never the NRHP point
(-94.02417001299995, 34.92287037700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×15.1 m frame (u at 1.5°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 4.2 m / total 7.0 m. Eave 4.2 m/ridge 7.0 m, tower to approx 10.7 m, from one-story form and photo proportion; Overture height 5.33 m is below ridge.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - scott/86001207

Scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: footprint 16.8x15.1 m (254 m2) is far wider than the nave in the photo; nave modelled 10.4 m wide centred inside it, so model does not fill its footprint
footprintProblem: too-big

Massing/roof: steep gable nave, projecting one-third-width narthex, square bell tower piercing the front ridge with pyramid roof/finial, and 1964 rear shed addition all present. Openings: five 6/1 windows each side, one each side of narthex, central double door - as documented. Features: louvered tower vents on three sides and finial correct. Materials: white weatherboard, dark asphalt shingles, fieldstone foundation band. Footprint: point-in-footprint identity is strong (score 90) but polygon is ML-widened/merged; footprint fit <3 demotes despite mean >=3.5. Regression/detail: window rhythm regular, tower/spire silhouette correct, no invented dormers/chimneys.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
