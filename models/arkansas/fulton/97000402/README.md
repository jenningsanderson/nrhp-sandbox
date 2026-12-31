---
nrhp_ref: '97000402'
name: Camp Methodist Church
state: arkansas
county: fulton
city: Camp
address: AK 9, approximately 6 mi. E of Salem
gers_id: 3fe5ed1c-6003-4663-bf2a-062527bf9a9b
overture_version: 4
status: held
held_reason: 'identity held: see README match decision'
lon: -91.73819872
lat: 36.412155
eave_height_m: 4.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000402
sculpt: sculpt.py
anchor:
  lon: -91.73819872
  lat: 36.412155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000033c0e2840ef56c0b09c73a6bf344240a40bfb873eef56c06938656ebe344240876bb5873def56c085fde8e5c1344240bc1fb75f3eef56c0ba6ccf87c2344240ce2e84413eef56c0d238d4efc2344240c20a010a3fef56c0e32dfc85c3344240033c0e2840ef56c0b09c73a6bf344240
  bbox:
  - -91.7382908
  - 36.4120615
  - -91.7381305
  - 36.4122169
publishable: false
footprint_problem: none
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
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000402 — Camp Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1878 single-story frame church, white weatherboard, new continuous stone foundation, steeply pitched metal gable roof, bell tower projecting centre of front (north) facade capped metal end-gable roof, double-leaf 5-panel entry in tower under small metal shed roof, no front windows, 2 pointed-arch louvered vents in tower/gable + 2 small side vents, sides identical 3 symmetrically placed 1/1 pointed-arch windows, no chimneys; 1959 rear classroom addition drop-sided shed/saltbox wider than church, side 6/6 windows + inset porches, rear 5x 6/6 windows. Text PDF; Photos PDF not digitized.

## Match decision

Chosen GERS `3fe5ed1c-6003-4663-bf2a-062527bf9a9b` v4, score 32.3, dist 7.7 m,
area 133.6 m², sources Microsoft ML Buildings. nearest score 32.3 dist 7.7m area 133.6m2; rival 16.9m 287.5m2 merged/oversize rejected. Diagonal footprint on AR 9, front taken NE (+u). Assumptive identity_held.
Anchor = footprint ring vertex-mean (-91.73819872, 36.41215500), never the NRHP point
(-91.73805400799995, 36.41219876300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.0×11.0 m on footprint axes (u at 57°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.

Eave 4.0m, church ridge 7.6m, total 9.4m bell tower, steep metal gable from description; ML height 3.2m disregarded. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 97000402 Camp Methodist Church

Scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: 1959 rear classroom addition lacks its documented side 6/6 windows and inset porches (only the five rear windows are modelled), and the bell-tower cap reads detached in render.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: Section 7 text, Photos PDF not digitized. Single-storey white weatherboard church, steep metal gable, projecting central front bell tower with metal end-gable cap, double-leaf entry under shed roof, tower/gable louver vents, no front windows, three pointed-arch side windows each side, no chimneys, wider rear saltbox/shed addition with five rear windows — all present. Stone foundation band modelled. Assumptive nearest footprint, rival merged footprint rejected. Regression/detail: pointed windows regular, tower is a bell tower not spire, no chimney/dormer/signage invented.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.
