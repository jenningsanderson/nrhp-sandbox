---
nrhp_ref: 84002722
name: Jones Hall
state: new-hampshire
county: cheshire
city: Marlow
address: Church St.
gers_id: 45130ff5-9d20-42bd-bec7-7ab72974507e
overture_version: 4
status: finished
held_reason: null
lon: -72.199291125
lat: 43.116480100000004
eave_height_m: 7.2
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002722.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002722.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002722
sculpt: sculpt.py
anchor:
  lon: -72.199291125
  lat: 43.116480100000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f0236d99c20c52c0e71bd13deb8e4540cc61f71dc30c52c0360d4059e78e4540fdace8c5bf0c52c09c06fb65e68e4540570ff340bf0c52c04d158c4aea8e4540f0236d99c20c52c0e71bd13deb8e4540
  bbox:
  - -72.199409
  - 43.1164062
  - -72.1991732
  - 43.116554
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002722 — Jones Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held, awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1792 meeting house, 2.5-story rectangular 42x48ft white clapboard on granite, Greek Revival doric corner pilasters, fully pedimented 3-bay facade, central double doors with gable hood on brackets + 3-step stoop, 8/8 ground windows, paired tall narrow slot-like 2/2 second-story windows above; 12x12ft steeple base atop roof inset from facade rising about 12ft above ridge with entablature, two-stage platform, railing, corner pedestals; north/south 3 bays (south centre entry with hood, fire escape), rear 8/8 + 16/16 + gable 16/12, exterior brick chimney. Photo 1 viewed: white hall, truncated steeple platform, slot windows, side fire-escape stair.

## Match decision

ASSUMPTIVE identity_held: top candidate 45130ff5 223.9m2 dist10.4m score29.6 rectangular hall footprint at Church/Main Y; next 26.8m rejected. No name/address in Overture; identity_held flagged.
Chosen GERS `45130ff5-9d20-42bd-bec7-7ab72974507e` v4, score 29.6, dist 10.4 m, area 223.9 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.199291125, 43.116480100000004), never the NRHP point (-72.19927240699997, 43.116634961000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -11°).
2. Openings/features: doors/windows/dormers/bays per text/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/railings/buttresses as documented.

Heights eave 7.2 m / total 14.5 m from nomination description and photo
proportion. Unseen elevations follow documented rhythm; inference flagged above.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84002722 Jones Hall
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Assumptive 10.4 m match remains unverified; verify footprint identity against Church/Main Y before treating anchor as confirmed.
footprintProblem: unsure-match
White 2.5-story hall, pedimented 3-bay facade, central hooded double door and paired slot-like upper windows match text/photo.
Truncated 12x12 ft steeple platform with railing/corner pedestals is correctly not a spire; rear brick chimney and fire-escape landing present.
Model depth 17.0 m exceeds documented 48 ft (14.6 m), stretching side bays, though facade width is close to 42 ft.
Identity scrutiny: rectangular hall size/location converge, but no Overture name/address, so footprint fit is capped at 3.
