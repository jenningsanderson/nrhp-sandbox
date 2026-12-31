---
nrhp_ref: '100001680'
name: William H. and Marian D. Mason House
state: mississippi
county: jones
city: Laurel
address: 1050 N. 6th Ave.
gers_id: 0aaa779b-8265-4792-81b4-6cebdd1d75c8
overture_version: 4
status: finished
held_reason: null
lon: -89.13354899
lat: 31.70219987
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001680
sculpt: sculpt.py
anchor:
  lon: -89.13354899
  lat: 31.70219987
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bee5a03a8c4856c01da78d8fbbb33f4054d9c1d28a4856c023ac7c85bbb33f40c51edac78a4856c0c73da76accb33f4089450c3b8c4856c0ebb76576ccb33f40dc43673e8c4856c0887a66eec6b33f406ae4a9fd8c4856c005f86ef3c6b33f40b2c11d038d4856c0fe254e93beb33f409566f3388c4856c05729988cbeb33f40bee5a03a8c4856c01da78d8fbbb33f40
  bbox:
  - -89.1336067
  - 31.7020801
  - -89.1334705
  - 31.7023386
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001680 — William H. and Marian D. Mason House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1926 Pennsylvania farmhouse remodelled 1950s Colonial Revival, two-story rectangular plan c.5634 sq ft, steep gable/dormer asbestos-shingle roof, cream painted brick three elevations/weatherboard west rear, east facade c.92.7 ft in three gabled blocks, centre block 44.8 ft projecting with four fluted pilasters/modillioned cornice, cross-gabled entrance with oval window, shallow gabled portico on slender columns, double-leaf oak door/fanlight, 12/12 and 16/16 sash with shutters, north/south wings with gabled dormers, rear covered porch/walk to garage (garage excluded).

## Match decision

Chosen GERS `0aaa779b-8265-4792-81b4-6cebdd1d75c8` v4, score 90.0, dist 0.0 m,
area 299.8 m², sources Microsoft ML Buildings. Score 90 point-in-footprint, 299.8m2, 28.7x12.7m N-S long axis matching 92.7-ft east facade; adjacent 131.4m2 footprint rejected as garage/pool house.
Anchor = footprint ring vertex-mean (-89.13354899, 31.70219987), never the NRHP point
(-89.13349999999997, 31.702233000000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.7×12.7 m frame (u at -90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.0 m / total 10.6 m from nomination/photo
proportion. Held/identity flags: garage excluded. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Judge reviews

# Independent judge — Mason, William H. and Marian D., House (100001680)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 4

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
footprintProblem: none

Largest discrepancy: Centre block's four fluted pilasters, modillioned cornice and oval-window cross gable do not read, and wing end walls are blank.

## Evidence comparison

1926/1950s two-story cream brick, three gabled blocks, steep dormered roof, portico, 12/12 and 16/16 sash; model matches three-block massing, dormers, chimneys, portico and palette, footprint strong; garage excluded as flagged.

## Specific fix instructions

1. Add pilasters, cornice band and oval gable window; add shutters.
2. Open wing end/rear elevations with documented sash rhythm.

## Regression / detail pass

Dormer/window rhythm regular; no regression, detail is simplified not wrong.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
