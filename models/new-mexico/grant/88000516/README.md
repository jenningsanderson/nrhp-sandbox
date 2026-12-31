---
nrhp_ref: '88000516'
name: Trujillo, Maria J. and Juan, House
state: new-mexico
county: grant
city: Dwyer
address: E of NM 61 and S of Eby Ranch Rd.
gers_id: 4a76d95f-9e1c-4e74-a7d3-8092ed6f2f54
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87019918
lat: 32.6249676
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000516
sculpt: sculpt.py
anchor:
  lon: -107.87019918
  lat: 32.6249676
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007687b949b1f75ac03b408b0002504040a4784b28b3f75ac0477eb38300504040e1f5f46cb1f75ac086522058fa4f40407d64ce8eaff75ac0e45421d4fb4f40407687b949b1f75ac03b408b0002504040
  bbox:
  - -107.8703099
  - 32.6248274
  - -107.8700902
  - 32.6250611
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000516 — Trujillo, Maria J. and Juan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Single-file stuccoed adobe with zaguan (open roofed passage, arches notable, enclosed 1942), concrete skirt, corrugated gabled roof over original flat earthen roof/parapet, 2/2 and 4/4 double-hung, 3 single doors, adobe summer kitchen separate (not modelled). Photos 65-66 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `4a76d95f-9e1c-4e74-a7d3-8092ed6f2f54` v4, score 90.0, dist 0.0 m,
area 268.3 m², sources Microsoft ML Buildings, Overture name None.
Point-in-footprint score 90; 268m2 footprint fits long single-file house + summer kitchen area.
Anchor = footprint ring vertex-mean (-107.87019918, 32.6249676), never the NRHP point
(-107.87021052399996, 32.62496484900004).
Footprint problem: footprint may include summer kitchen.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22×8 m main block on footprint axes
   (u at 180°, front at +v), roof gable_u, plus documented wings where present.
2. Openings/features: 7 front bays, 2 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.4 m / total 5.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Roof pitch shallowed (total 5.4->4.35 m); zaguan made legible with arch piers/head and large passage arch; concrete skirt; openings made sparse.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Front quieted to near-blank photo facade (two small windows, doors + zaguan only), zaguan moved off-centre, parapet band replaced by viga ends, house shortened to exclude merged summer-kitchen area.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
