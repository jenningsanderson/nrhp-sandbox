---
nrhp_ref: 06001281
name: Marianna Waterworks
state: arkansas
county: lee
city: Marianna
address: 252 US 79
gers_id: 9792cddf-9bb0-4e58-84ff-98e276ef14fd
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -90.76562
lat: 34.77716183
eave_height_m: 3.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001281
sculpt: sculpt.py
anchor:
  lon: -90.76562
  lat: 34.77716183
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be24dfb600b156c0cc8580327c634140359df8c500b156c09365d2f07763414030702f1fffb056c0872de2e077634140b9f71510ffb056c0550d67237c634140be24dfb600b156c0cc8580327c634140
  bbox:
  - -90.7656722
  - 34.7770959
  - -90.7655678
  - 34.7772277
publishable: false
footprint_problem: complex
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

# 06001281 — Marianna Waterworks

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1937 PWA Waterworks Department Office (contributing building modelled; aeration/clear wells/wheel/well house not in footprint): rectangular 3-section stair-step plan rising south to north, short south facade with double doors, 4/4 windows, MARIANNA WATER DEPT inscription, flat parapet south section, 2-story middle, 2.5-story north gable section, Classical Revival brick. Photo in Text PDF viewed (SW view, awnings east); Photos PDF placeholder.
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

Nearest 9792cddf score 19.4, dist 20.6m (<=25m assumptive), 132.5m2, 9.2x14.4m N-S long plan directly north of NPS point on US 79, fits office photo length/3-section plan; next candidates 21.8m/25.7m are other waterworks structures. identity_held assumptive.
Chosen GERS `9792cddf-9bb0-4e58-84ff-98e276ef14fd` v4, score 19.4, dist 20.6 m, area 132.5 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-90.76562000, 34.77716183), never the NRHP point (-90.76561008199997, 34.776910212000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.2×14.4 m frame (u at 0°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 3.6 m / total 8.2 m from story count and text/photo proportion.
Palette wall [0.5, 0.3, 0.24, 1] roof [0.4, 0.42, 0.45, 1] accent [0.2, 0.24, 0.28, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — lee/06001281

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: middle section modelled with a gable roof where Section 7 and the photo show a two-story section under a flat metal roof (only the tallest north section is gabled)
footprintProblem: complex

Stair-step south-to-north office massing, short south facade with double door, inscription band and east awnings are recognisable from the photo, but awnings are undersized, 4/4 rhythm is generic, and only the office of the waterworks complex is modelled. Identity: identity_held assumptive nearest at 20.6 m (score 19.4); other waterworks structures nearby, so footprint fit cannot score above 2.

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
