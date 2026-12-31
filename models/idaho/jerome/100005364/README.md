---
nrhp_ref: '100005364'
name: Greenwood School
state: idaho
county: jerome
city: Hazelton
address: 2398 East 990 South
gers_id: 1dc12440-367d-48b5-9f2b-ead634917e58
overture_version: 4
status: held
held_reason: held pending review
lon: -114.0501332
lat: 42.5767902
eave_height_m: 4.2
total_height_m: 9.6
materials:
  nomination_text: https://history.idaho.gov/wp-content/uploads/Greenwood_School_100005364.pdf
  nomination_photos: https://history.idaho.gov/wp-content/uploads/Greenwood_School_100005364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005364
sculpt: sculpt.py
anchor:
  lon: -114.0501332
  lat: 42.5767902
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bb9a3c6535835cc0ce37a27bd6494540bb9a3c6535835cc022c66b5ed54945405587dc0c37835cc0c2bd326fd54945400dc1711937835cc0427bf5f1d0494540513239b533835cc0a1832ee1d0494540b03a72a433835cc0fdbb3e73d6494540bb9a3c6535835cc0ce37a27bd6494540
  bbox:
  - -114.050238
  - 42.576687
  - -114.050027
  - 42.576858
publishable: false
footprint_problem: none
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005364 — Greenwood School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

SHPO substitute (NPS Text/Photos not digitized, placeholder PNG): 2020 nomination Section 7 + Photos 3-7 viewed. One-story Craftsman cross-gable school c.1914, main massing approx 50x60ft, faces south, clapboard walls, shingle gables with stickwork, wide eaves/exposed rafters, cupola with pyramidal roof and louvered openings over south entry, projecting south gable bay flanked by shed-roof bays, small gabled portico (later) over double-door entry with 20-light transom, east/west side-gable elevations each with three pairs of classroom windows and louvered gable opening, shed bays with three 6/1 windows each, NE round-arch gabled entry (plain modelled), north rear wall plain with two small windows, three interior brick chimneys, basalt foundation. Photo 3 south+west looking northeast; Photo 6 east looking west; Photo 7 south+east looking northwest.

## Match decision

Point-in-footprint score 90; outline 17.3x18.9m vs documented 15.2x18.3m, identity verified by address/dims/south front. Chosen 1dc12440-367d-48b5-9f2b-ead634917e58 v4 score 90.0,
dist 0.0 m, area 288.6 m2. Anchor = footprint ring
vertex-mean (-114.0501332, 42.5767902), never the NRHP point (-114.05015499999996, 42.576726000000065).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 4.2 m / total 9.6 m from nomination form,
documented dimensions and photo proportion. Wall [0.78, 0.74, 0.66, 1], roof
[0.35, 0.38, 0.34, 1], accent [0.1, 0.14, 0.18, 1], texture clapboard; wall texture carries
colour, wall baseColorFactor white.
Gaps: Weathered/boarded glazing modelled as dark sash; portico and NE entry simplified; addition-removal north wall plain as documented.
SHPO substitute used (NPS not digitized); Mapillary not used.

## Judge reviews

# Independent judge — stage-3 — 100005364 Greenwood School

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 4
- features: 3.5
- materials/color: 3
- footprint fit: 4
- mean: 3.70

## Verdict
PASS

## Largest discrepancy
Roof reads near-black green and walls uniform beige versus weathered shingles/clapboard and shingle gables with stickwork in Photos 3-7; cupola/portico simplified and NE round-arch entry plain.

## footprintProblem
none

Cross-gable massing, projecting south bay with shed bays, cupola, three chimneys and paired classroom windows on both side elevations match Section 7/photos; point-in-footprint outline 17.3x18.9m vs documented ~15.2x18.3m.
