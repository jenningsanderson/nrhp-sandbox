---
nrhp_ref: 82001670
name: Mason--Watkins House
state: new-hampshire
county: cheshire
city: Surry
address: RD
gers_id: 2fdd9705-9ab0-4f1a-8188-599d2ec7acf0
overture_version: 4
status: finished
lon: -72.33800625
lat: 42.986523983
eave_height_m: 6.6
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001670
sculpt: sculpt.py
anchor:
  lon: -72.33800625
  lat: 42.986523983
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004ee08c50a21552c05322895e467e4540418b5bbba31552c0713b342c467e4540945ba49aa31552c0ddf75e32447e4540a2467c829f1552c0062f55c4447e4540fca5eac39f1552c05e3a9caf487e454030b0d870a21552c0aba9d150487e45404ee08c50a21552c05322895e467e4540
  bbox:
  - -72.3381184
  - 42.9864562
  - -72.3378607
  - 42.9865932
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 82001670 — Mason--Watkins House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1832 two-and-half-story central-chimney frame dwelling, fieldstone/granite foundation, five-bay facade central doorway rectangular transom, 12/12 sash square-edged casings, moulded cornice; north elevation two windows/floor + attic gable window, south three/floor + gable; long 1.5-story gable wing attached west(rear), south wall flush, kitchen + former carriage shed/garage, shed privy at west end; brick chimney through roof in front of ridge. Photo p1 viewed: white five-bay front, central door, chimney.

## Match decision

ASSUMPTIVE identity_held: nearest candidate score 29.5 dist 10.5m 222.2m2; L-shaped footprint (main east block + narrower west wing flush south) converges with nomination plan. Next candidate 28.3m NW rejected. Chosen GERS `2fdd9705-9ab0-4f1a-8188-599d2ec7acf0` v4, score 29.5,
dist 10.5 m, area 222.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.338006250, 42.986523983), never the NRHP point
(-72.33794906599996, 42.98668373300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof and documented wings/extensions
   (u axis 90.0°; see sculpt.py `massing()`).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (`openings()`).
3. Refinement: bands/cornices, chimneys, porch/tower/bays, steps as documented
   (`refinement()`); lettering not modelled.

Heights eave 6.6 m / total 9.7 m from nomination
form/dimensions and photo proportion. Unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001670 Mason--Watkins House
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Add the shed-roofed privy at the wing's west end and verify the assumptive L-shaped match.
footprintProblem: unsure-match
2.5-storey five-bay central-chimney frame house, central door with rectangular transom, moulded cornice and long 1.5-storey rear wing flush on the south match Section 7/photos.
Openings are exact where documented: north two per floor plus gable, south three per floor plus gable, regular 12/12 rhythm.
Wing kitchen chimney and carriage-shed opening present; west-end privy shed missing and wing windows generic.
Assumptive nearest footprint, but L-shape (main east block, narrower west wing) converges strongly with nomination plan and model fills it.
