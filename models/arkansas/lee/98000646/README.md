---
nrhp_ref: '98000646'
name: Plummer, John A., House
state: arkansas
county: lee
city: Marianna
address: 269 Pearl St.
gers_id: d844a0e7-cd84-4e89-9a17-b82e91397c1a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -90.7620115
lat: 34.78114457
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000646
sculpt: sculpt.py
anchor:
  lon: -90.7620115
  lat: 34.78114457
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007347a412c3b056c012cd4de5fe634140785d64a7c4b056c09b8246fafe6341401e5a1aaec4b056c096b1a19bfd6341401821e120c6b056c0f5e7ecaefd634140be1d9727c6b056c05b57714ffc6341403ccc4d8ac5b056c0209be447fc6341400c48b192c5b056c05c01857afa634140a1aeff84c4b056c07a48426cfa634140ef906280c4b056c08bc7a06efb634140de9ed623c3b056c05610035dfb6341407347a412c3b056c012cd4de5fe634140
  bbox:
  - -90.7620944
  - 34.7810798
  - -90.7619063
  - 34.7812188
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000646 — Plummer, John A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1900 two-story frame Queen Anne/Colonial Revival house, weatherboard, belt course, dentil cornice, low gable-on-hip composition roof, gingerbread small gables, hip dormers with louvered vents, two interior chimneys, shed-roof wraparound porch east+south on Tuscan columns with rounded turret+finial at SE corner, beveled bay projections with brackets, leaded/stained glass. Front east (-v in frame, u=north). Section 7 read; text-led.
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

Nearest d844a0e7 score 32.5, dist 7.5m (<=25m assumptive), 175.2m2, height 5.82m fits two-story house vs 13.6m neighbour (188.5m2, h3.58, likely carriage/storage). identity_held assumptive with height convergence.
Chosen GERS `d844a0e7-cd84-4e89-9a17-b82e91397c1a` v4, score 32.5, dist 7.5 m, area 175.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-90.76201150, 34.78114457), never the NRHP point (-90.76207280299997, 34.781253727000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.9×15.3 m frame (u at 90°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 7.0 m / total 9.6 m from story count and text/photo proportion.
Palette wall [0.8, 0.78, 0.72, 1] roof [0.3, 0.3, 0.32, 1] accent [0.35, 0.3, 0.28, 1], texture weatherboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — lee/98000646

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: beveled bay projections with brackets and the small gingerbread gables (east elevation and over south bay) are missing; hip dormers with louvered vents are modelled as glazed dormers
footprintProblem: wrong-building

Two-story weatherboard massing, belt course, dentil band, wraparound shed porch on Tuscan columns and rounded SE turret with finial match Section 7 in broad form. Roof is a plain hip rather than gable-on-hip, leaded/stained glass is not distinguished, and bay rhythm is generic. Identity: identity_held assumptive nearest at 7.5 m (score 32.5, height convergence only), so footprint fit is capped at 2.

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
