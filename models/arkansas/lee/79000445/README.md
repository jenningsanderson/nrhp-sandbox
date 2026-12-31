---
nrhp_ref: '79000445'
name: Elks Club
state: arkansas
county: lee
city: Marianna
address: 67 W. Main St.
gers_id: 8b6cd86d-cc91-434c-b18c-b81b74d5d084
overture_version: 3
status: finished
held_reason: null
lon: -90.75989041
lat: 34.77323796
eave_height_m: 7.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000445
sculpt: sculpt.py
anchor:
  lon: -90.75989041
  lat: 34.77323796
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000c642c89a2b056c03739d78bfc62414035af8ff3a3b056c0fc7c4a84fc624140a6f4a7e8a3b056c0d5cdc5dff6624140f4f0af2fa3b056c028cc20e3f66241400012972da3b056c08e97c9cbf5624140d1dbe918a1b056c01d52b1d6f5624140fb5a971aa1b056c04613ded4f6624140ae1fac10a0b056c05850bddaf6624140d2996a1ca0b056c085324399fc624140e990e56ea1b056c04976b691fc62414054d10e6ea1b056c038afa01ffc62414077a45588a2b056c02672c119fc6241400c642c89a2b056c03739d78bfc624140
  bbox:
  - -90.7600068
  - 34.7731261
  - -90.7597696
  - 34.7733337
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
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

# 79000445 — Elks Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1911 red-brick Elks Club, horizontal massing, wide bracketed overhangs, central covered porch on two outer brick posts + two inner Doric columns with simple pediment set back from roofline, iron balconies under outer second-story front (north) windows, one-story east wing with balcony entered by French doors from ballroom, stained-glass elk window filling south stair wall. Section 7 read; photo pages in Text PDF not separately rendered - text-led.
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

8b6cd86d score 90.0 point-in-footprint, 443.8m2, margin 64.5 over library candidate; name in Overture is current Chamber use (east wing). Identity confident.
Chosen GERS `8b6cd86d-cc91-434c-b18c-b81b74d5d084` v3, score 90.0, dist 0.0 m, area 443.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-90.75989041, 34.77323796), never the NRHP point (-90.75999375799995, 34.77328193100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.4×22.7 m frame (u at 0°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 7.4 m / total 9.0 m from story count and text/photo proportion.
Palette wall [0.52, 0.28, 0.22, 1] roof [0.3, 0.28, 0.27, 1] accent [0.75, 0.55, 0.25, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — lee/79000445

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: front bay rhythm is simplified (four outer windows plus centre) and the south stained-glass elk window is a plain large opening with no elk/glass colour
footprintProblem: none

Horizontal two-story red-brick massing, wide overhang, central pedimented porch on brick posts plus Doric columns, iron balconies under outer upper front windows, one-story east wing with roof balcony and French door, and south stair stained-glass opening all match Section 7. Windows stay regular; no regression from stage 1 massing to stage 3 detail. Identity: confident, point-in-footprint score 90.0.

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
