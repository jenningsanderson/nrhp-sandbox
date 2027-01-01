---
nrhp_ref: '02001053'
name: Brown, Dr. Flavius, House
state: west-virginia
county: nicholas
city: Summersville
address: Old Wilderness Rd.
gers_id: 325842ea-bcf1-4aa2-9be5-12b12699edd4
overture_version: 2
status: finished
held_reason: null
lon: -80.8499047125
lat: 38.277193600000004
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001053
anchor:
  lon: -80.8499047125
  lat: 38.277193600000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000014b35e0c653654c0aab5d5517a23434085ca64dd643654c06984c83379234340682dbb16633654c0bc687eeb79234340b5de6fb4633654c043ca4faa7d23434096ed9e97653654c0cc6bdbe67c234340140f8354653654c07f78a74c7b234340676902a0653654c0fdc79d2d7b234340f6dece74653654c0038b0d277a23434014b35e0c653654c0aab5d5517a234340
  bbox:
  - -80.8499527
  - 38.2771363
  - -80.8497979
  - 38.2772725
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001053 — Brown, Dr. Flavius, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Neoclassical Revival house c.1925, 2-story c.2400 sq ft, German siding, stone foundation, west main facade six 6/1 sash second floor and 9/1 first in two groups of three, two-story gabled portico with slender Doric columns, entrance transom/sidelights, north 1-story hip porch, east rear near-copy with enclosed porch, brick chimneys. Photos: white siding, hip roof, tall central portico with pediment and semicircular attic window.


## Match decision

Dist 0.8 m score 39.2, 139.1 m2 stepped footprint incl. portico/porch projections; accepted.
Anchor = footprint ring vertex-mean (-80.8499047125, 38.277193600000004),
never the NRHP point [-80.84991439199996, 38.277138550000075]. Footprint 139.1 m2,
dist 0.8 m, score 39.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 8.6 m from nomination
description + photo proportion; Overture height 8.627556800842285 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Judge reviews

# JUDGE — 02001053 Brown, Dr. Flavius, House

Independent judge (did not sculpt). Evidence: Section 7/photos (c.1925 Neoclassical Revival, German siding, stone foundation, west facade six 6/1 sash above and 9/1 in two groups of three below, two-story gabled Doric portico, semicircular attic window, north hip porch, rear near-copy with enclosed porch, brick chimneys); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | Two-story hip-roof block, tall gabled portico and north hip porch match photo massing; rear enclosed porch not distinguished. |
| Openings/bays | 3.5 | Grouped front sash and centre door correct, but a seventh centre second-floor window is added behind the portico against documented six; sash divisions not modelled. |
| Features | 3.5 | Slender portico columns, pediment arch window, bands and chimneys present; entrance transom/sidelights and shutters token/absent. |
| Materials/color | 3.5 | White siding and dark roof match photos; stone foundation reads as plain pale slab. |
| Footprint fit | 3.5 | 139.1 m2 stepped footprint including portico/porch projections at 0.8 m, score 39.2; rectangular volumes approximate the steps. |

Final scores: 4.0/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Centre second-floor window behind the portico breaks the documented six-window west facade.

Specific fix instructions:
- Remove/verify the centre upper front window; add transom/sidelights and distinguish rear enclosed porch.
- Regression/detail: grouped bay rhythm regular, pediment/attic-window silhouette correct, chimneys present without invented ornament.

footprintProblem: none
