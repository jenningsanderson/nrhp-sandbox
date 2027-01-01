---
nrhp_ref: '04000523'
name: Y Service Station and Cafe
state: oklahoma
county: custer
city: Clinton
address: 1733 Neptune Dr.
gers_id: 4afbb3a8-cf12-4389-80eb-6269d704eb03
overture_version: 4
status: finished
held_reason: null
lon: -98.9800812
lat: 35.4825633
eave_height_m: 3.9
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000523.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000523.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000523
sculpt: sculpt.py
anchor:
  lon: -98.9800812
  lat: 35.4825633
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000723e2b1fb8be58c047713381c7bd41402a7288b8b9be58c0cf3a996ec8bd4140e277d32dbbbe58c0af4e84c3c1bd41402a447694b9be58c026851ed6c0bd4140723e2b1fb8be58c047713381c7bd4140
  bbox:
  - -98.9801745
  - 35.4824474
  - -98.9799879
  - 35.4826792
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000523 — Y Service Station and Cafe

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937 Mission Revival Y Service Station and Cafe, white stucco, flat roof, curved/raised parapet, blue metal-tile mansard canopies and blue rowlock coping. North point two stories (office above plate-glass station front, Route 66 shield sign, casements wrapping east), dropping to one story for south two-thirds: enclosed service bay centre-west with small windows, cafe plate glass south-west, south door+horizontal window, east rear with restroom doors and exterior stair to upper door. Photos 1-3 viewed (north and east elevations).

## Match decision

Chosen GERS `4afbb3a8-cf12-4389-80eb-6269d704eb03` v4, score 90.0, dist 0.0 m,
area 224.3 m², sources Microsoft ML Buildings, margin 90.0.
score 90.0 point-in-footprint, margin 90 over 243m neighbour; 23.9x9.4m rectangle on NE-SW axis fits the trapezoidal plan approximately; clipped corners not in ML outline, flagged.
Anchor = footprint ring vertex-mean (-98.9800812, 35.4825633), never the NRHP point
(-98.98013373299995, 35.482479839000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 70.2°,
   u -12.0..12.0 m, v -4.7..4.7 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, awnings/porch/turret/signage as documented;
   lettering not modelled.

Heights eave 3.9 m / total 7.2 m from nomination description and
photo proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient (for 100002874, photos embedded in Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 04000523 Y Service Station and Cafe
Independent judge (separate from sculptor, wave4). Evidence: cache-ok3-3 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Route 66 shield sign lettering absent and curved/raised parapet simplified; plate-glass fronts small in render
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Mission Revival white stucco station/cafe with two-story north point dropping to one-story south, blue mansard canopies/coping, service bay, cafe glass and exterior stair matches photos; point-in footprint score 90.
Regression/detail check: Casements/plate glass regular, stair present, no spurious dormers/chimney; signage blank shield.
