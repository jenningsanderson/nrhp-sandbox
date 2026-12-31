---
nrhp_ref: '82003332'
name: Ilfeld Warehouse
state: new-mexico
county: socorro
city: Magdalena
address: Main St.
gers_id: 1d70516b-5c6c-4ed6-96b7-b9e65d5ffa5d
overture_version: 2
status: finished
held_reason: null
lon: -107.2444749
lat: 34.11833163
eave_height_m: 7.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003332
sculpt: sculpt.py
anchor:
  lon: -107.2444749
  lat: 34.11833163
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000d79bbdd8a0cf5ac09472adac230f414006483481a2cf5ac01a868f88290f414005e33b8ca4cf5ac04b1064f3270f414035c3fccba4cf5ac0b05f0bd5280f414003e89c44a9cf5ac0949a875d250f4140df28c302a9cf5ac0f38e5374240f41406fbbd05ca7cf5ac0a937fe9f1e0f4140d79bbdd8a0cf5ac09472adac230f4140
  bbox:
  - -107.2447063
  - 34.1181221
  - -107.2441923
  - 34.118455
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003332 — Ilfeld Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo view NW viewed. North end Main, 1913 two-story red brick stone foundation gable roof, east street facade stepped parapet following roofline, centre door symmetrically placed double-hung, large painted Ilfeld sign, covered wood loading dock east + north, 6/4 windows concrete sills/lintels, west blank small eave windows, two brick chimneys, wooden hip-roof pavilion centre, rear hip.

## Match decision

Top candidate score 106.3 point-in-footprint name 'Charles Ilfield Company Warehouse' 976.7m2; accepted (spelling variant).
Chosen GERS `1d70516b-5c6c-4ed6-96b7-b9e65d5ffa5d` v2, area 976.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.24447490, 34.11833163), never the NRHP point (-107.24442579199996, 34.11834762400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.6×25.1 m frame (u at 24.9°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 7.4 m / total 9.6 m from nomination form and photo proportion.
Gaps/inference: Loading dock as platform; sign lettering not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Gable roof with ridge along the building so the east street facade is the gable end, with a stepped parapet following the roofline in four steps; symmetric east windows/centre door, large painted sign panel with letter ticks, covered loading docks east and north (decks, canopies, posts), regular long-side windows, small eave windows on the blank west wall, and the central hip-roof pavilion. Remaining: lettering as ticks, rear hip simplified into the main gable.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
