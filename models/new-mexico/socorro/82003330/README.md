---
nrhp_ref: '82003330'
name: Hall Hotel
state: new-mexico
county: socorro
city: Magdalena
address: 2nd and Spruce Sts.
gers_id: 4dff03cd-8729-4a2b-8af2-18e618c34d07
overture_version: 2
status: finished
held_reason: null
lon: -107.2416028
lat: 34.11677828
eave_height_m: 7.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003330
sculpt: sculpt.py
anchor:
  lon: -107.2416028
  lat: 34.11677828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002aef99db73cf5ac051227832ee0e4140db8d999f76cf5ac0ec6580b0f80e4140756094fb78cf5ac0058074fbf60e4140c4c1943776cf5ac0fefb427eec0e41402aef99db73cf5ac051227832ee0e4140
  bbox:
  - -107.2417592
  - 34.1165922
  - -107.2414464
  - 34.1169644
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003330 — Hall Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo view NE viewed. NW corner Spruce/Second, large two-story red brick hip roof, two-story spindle-post veranda around two sides, shingled roof brick chimneys, hipped dormer N/E/S and three west, exposed rafters broad veranda eaves, sill/string courses, front entrance south end stone entry, wood double-hung segmental arches stilted first story.

## Match decision

REASSIGNED to candidate 4 named 'Magdalena Hall Hotel' 560.5m2 dist48m, size fits boundary 15x35m hotel; small near footprints rejected. Flagged.
Chosen GERS `4dff03cd-8729-4a2b-8af2-18e618c34d07` v2, area 560.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.24160280, 34.11677828), never the NRHP point (-107.24222305399996, 34.117035428000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.7×14.5 m frame (u at 113.7°, front W), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 7.2 m / total 10.2 m from nomination form and photo proportion.
Gaps/inference: Veranda on front only in model (second side noted). Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Two-story spindle veranda rebuilt around both long sides (posts, rails and roofs at both levels) instead of the short end only; segmental-arch windows in regular rhythm on both floors and long walls, string course, hipped dormers on both long slopes, and stone entry at the end. Remaining: veranda spindle detail as rails, dormer count regularised.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
