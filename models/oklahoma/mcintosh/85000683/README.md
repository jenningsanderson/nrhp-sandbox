---
nrhp_ref: '85000683'
name: McIntosh County Courthouse
state: oklahoma
county: mcintosh
city: Eufaula
address: 110 N. 1st St.
gers_id: 6bc0c5f9-aad2-4f92-9423-46cdc3bc3d67
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.58417148
lat: 35.28714873
eave_height_m: 11.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000683.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000683.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000683
sculpt: sculpt.py
anchor:
  lon: -95.58417148
  lat: 35.28714873
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007ba180ed60e557c0236d3e09c7a441406635b80867e557c02f015361c7a4414084aa871e67e557c0fb41b85dc3a4414043d83a8265e557c0c68a1a4cc3a4414043d83a8265e557c00bf4e4f5bba441400f75c4c661e557c00bc6d2d1bba441400f75c4c661e557c05801bedbbca441402273c00960e557c0ed9282b8bca4414093b8d8fe5fe557c0bac8f3cfc2a441400a5c68f860e557c066de05a5c3a441407ba180ed60e557c0236d3e09c7a44140
  bbox:
  - -95.5844189
  - 35.2869818
  - -95.5839841
  - 35.2873346
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000683 — McIntosh County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Three-story red-brick McIntosh County Courthouse, raised main entrance second floor via concrete stair with brick banisters, stone cornice/frieze + low brick parapet, white wood window frames, square/diamond stone decorations above second windows, plain brick pilasters with stone capitals/bases between bays, small stone pediment over doorways, central projection each side, flat roof, single brick chimney SW; photos show 5-bay front, central entry bay.

## Match decision

Chosen GERS `6bc0c5f9-aad2-4f92-9423-46cdc3bc3d67` v1, score 90.0, dist 0.0 m,
area 1177.9 m², sources OpenStreetMap.
point-in-footprint score 90.0 area 1177.9 m2 39.8x38.3 m square courthouse.
Anchor = footprint ring vertex-mean (-95.58417148, 35.28714873), never the NRHP point
(-95.58431799099998, 35.28718724100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.8×38.3 m block (centre offset -2.75,0.88 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 11.0 m / total 12.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): flat parapet, raised stair/banisters, pilasters, stone cornice, diamond ornaments, deeper brick. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 85000683 McIntosh County Courthouse
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: 39.8x38.3m square footprint renders as huge pyramidal-roof slab; raised second-floor entrance stair, pilasters, stone cornice/parapet and diamond decorations absent, red brick pale
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story courthouse window grid and central projection are coded and identity point-in, but 5-bay front hierarchy, white frames and chimney do not read at this massing scale.
Regression/detail check: Windows regular, chimney not visible, no spurious dormers; entrance pediment/stair silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: 39.8x38.3m square footprint renders as huge pyramidal-roof slab; raised second-floor entrance stair, pilasters, stone cornice/parapet and diamond decorations absent, red brick pale
footprintProblem: too-big
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (flat parapet, raised stair/banisters, pilasters, stone cornice, diamond ornaments, deeper brick). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
