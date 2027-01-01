---
nrhp_ref: '100012053'
name: Coin School
state: minnesota
county: kanabec
city: Mora
address: 805 Forest Avenue West
gers_id: 0bb8ff91-2ad1-476b-a209-0025d92c2ae9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.30811367
lat: 45.8737657
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012053
sculpt: sculpt.py
anchor:
  lon: -93.30811367
  lat: 45.8737657
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bf93bb74b85357c06281afe8d6ef4640deb53aefb55357c0eb0896d9d6ef46400e3ad7e6b55357c0c6f8307bd9ef4640f42d1801ba5357c0a3ac8493d9ef4640b988940bba5357c09852f245d6ef4640b372d476b85357c03317b83cd6ef4640bf93bb74b85357c06281afe8d6ef4640
  bbox:
  - -93.3082303
  - 45.8737255
  - -93.3079774
  - 45.8738274
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3a7b7c8e-76aa-44ba-a64b-f5df94ceb460
  judge_agent: b07b229b-cf9f-406c-9d57-f13fcc00b429
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012053 — Coin School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-story frame schoolhouse, 1899 front-gabled one-room + 1911 side-gabled rear addition = T plan, cross-gabled; relocated 1995 to Kanabec History Center, facade now east; poured-concrete foundation; wood lap siding, corner boards; east shed-roof vestibule/coat/restroom with centered door, gabled wall-dormer hood with fanlight-like ornament, square fixed windows flanking; three-section belfry piercing main gable above vestibule, deck-on-hip caps, pyramidal convex top, open arched top section with bell+railing; south 1899 side six 1/1 double-hung + clerestory; 1911 south three square fixed + gable louver; west seven 1/1; north louver+attic door, shed vestibule in north ell; asphalt shingle roofs, boxed cornices. MN nomination Section 7 read (NPS not digitized).

## Match decision

Chosen GERS `0bb8ff91-2ad1-476b-a209-0025d92c2ae9` v2, score 90.0, dist 0.0 m,
area 190.5 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in-footprint, 190.5m2, margin 90; T/notched outline 19.4x11.1m fits cross-gabled plan.
Anchor = footprint ring vertex-mean (-93.30811367, 45.87376570), never the NRHP point
(-93.30813247699996, 45.87376206400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as documented; lettering not modelled.

1899 east front-gable block + 1911 west side-gable block, east vestibule shed, 3-stage belfry with open arched bell stage, documented window counts per elevation. Heights eave 4.2 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (MN SHPO PDF for Coin School) were sufficient.

## Judge reviews

# Judge review — 100012053 Coin School

Independent judge (separate from sculptor), stage-3 candidate render compared with nomination Section 7/photos in cache-mn8. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3.0/2.5/2.5/3.5/4.0 = 3.10
Verdict: HELD
Largest discrepancy: Three-section belfry with open arched bell stage and pyramidal convex cap renders as a small squat dark stack, losing the school's identifying silhouette.
footprintProblem: none

Evidence: MN nomination Section 7 (NPS not digitized, no photo sheet in cache): 1899 front-gabled one-room + 1911 side-gabled rear addition, T/cross-gabled plan, east shed vestibule with centred door and gabled hood, three-section belfry piercing main gable, south six 1/1 + clerestory, 1911 south three square fixed + louver, west seven 1/1, lap siding, asphalt roofs, concrete foundation.
Massing/roof: cross-gabled T massing present but roof planes merge into one oversized dark mass and east front gable/vestibule relationship is muddled.
Openings/bays: documented counts coded, but render shows irregular/X-triangulated windows and clerestory/louvers not legible.
Features: vestibule and hood attempted; belfry sections, open arches, bell/railing and convex pyramidal top not readable; north ell vestibule absent.
Materials/colour: white lap siding/dark asphalt/concrete broadly right.
Footprint fit: score 90 point-in, 190.5 m2 T/notched outline fits plan well; foundation plinth in render overhangs as a slab.
Regression/detail check: window counts regular in code but render regularity poor; belfry is neither spire nor statue but must be open arched stage, not solid stack. Rebuild belfry and separate roof planes.
