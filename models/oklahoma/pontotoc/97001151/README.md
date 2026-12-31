---
nrhp_ref: '97001151'
name: Roff Armory
state: oklahoma
county: pontotoc
city: Roff
address: Jct. of Burns and N. 9th Sts.
gers_id: df259ce2-87bd-4d00-b9fc-829adfd15b12
overture_version: 2
status: finished
held_reason: null
lon: -96.84270813
lat: 34.6281282
eave_height_m: 6.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001151
sculpt: sculpt.py
anchor:
  lon: -96.84270813
  lat: 34.6281282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e2b26554f43558c0f22213f06b5041406b515557f43558c075caa31b615041406b76ee87e93558c0108f69126150414017789384e93558c08de7d8e66b504140e2b26554f43558c0f22213f06b504140
  bbox:
  - -96.8430384
  - 34.6279624
  - -96.8423778
  - 34.628294
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001151 — Roff Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

One-story native limestone armory 125x200ft, central north-south barrel-roof drill hall, flat-roof east/west office/garage sections, equal east/west elevations with pedimented entry bays/piers/wing walls, battlement parapets/pilaster towers with gun-slit recesses, 15/10-light windows (covered), south arched overhead doors (4 each side section + central), stone coping. Photos 1-2 viewed.

## Match decision

Chosen df259ce2 score115 point-in+name-sim1.00 area2208.2m2, 60.6x36.6m vs nomination 200x125ft (61.0x38.1m) exact.
Chosen GERS `df259ce2-87bd-4d00-b9fc-829adfd15b12` v2, score 115.0, dist 0.0 m,
area 2208.2 m², Overture height 5.7802629470825195, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-96.84270813, 34.62812820), never the NRHP point
(-96.84282748599998, 34.628168182000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -30.3..30.3 m at 0°, v -18.3..18.3 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.

Heights eave 6.2 m / total 10.5 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 97001151 Roff Armory
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3.5/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: battlement parapets/pilaster towers with gun-slit recesses and pedimented entry bays are underscaled; covered 15/10-light windows read as small arches.
footprintProblem: none
Critique: Point-in named footprint 60.6x36.6 m matches 200x125 ft nomination; central barrel drill hall, flat side sections, arched overhead doors and limestone palette fit photos.
Regression/detail check: Arched doors/windows regular; barrel silhouette correct, no spurious dormers/signage.
