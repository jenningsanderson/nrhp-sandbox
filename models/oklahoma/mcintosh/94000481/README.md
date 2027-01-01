---
nrhp_ref: '94000481'
name: Eufaula Armory
state: oklahoma
county: mcintosh
city: Eufaula
address: 48 Memorial Dr.
gers_id: ee6a971a-738c-43a5-a53c-e8f2c5b4c2a5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.58182423
lat: 35.28935829
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000481.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000481.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000481
sculpt: sculpt.py
anchor:
  lon: -95.58182423
  lat: 35.28935829
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000077c7180e3ae557c09ced1ba908a541405a6cee4339e557c04ff4af9b08a5414036c41d1439e557c08cc5257d10a5414009e5d8d53fe557c0210f33ea10a54140030efc0340e557c00d198f5209a54140a4da4c2a3fe557c0c01f234509a5414092cb7f483fe557c0c8da954c04a541403c399e2a3ae557c03ac489f903a5414077c7180e3ae557c09ced1ba908a54140
  bbox:
  - -95.5820322
  - 35.2891838
  - -95.5816088
  - 35.2895787
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.5
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000481 — Eufaula Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1935-37 WPA Eufaula Armory single-story roughly rectangular 120x140 ft, barrel-roofed drill hall + flat-roofed administrative section south centered, random rusticated sandstone walls, concrete coping, tall narrow multi-pane hopper windows steel frames, Art Deco pilasters/triangular parapets/vertical embrasures, south portal stepped piers, pediment pilasters, carved eagle + Thunderbird plaque over double doors, window groupings of four flanking; photos show stone front, barrel hall behind.

## Match decision

Chosen GERS `ee6a971a-738c-43a5-a53c-e8f2c5b4c2a5` v4, score 90.0, dist 0.0 m,
area 1442.0 m², sources Microsoft ML Buildings.
point-in-footprint score 90.0 area 1442 m2 37.5x42.4 m = nomination 120x140 ft.
Anchor = footprint ring vertex-mean (-95.58182423, 35.28935829), never the NRHP point
(-95.58191329599998, 35.28935695700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.5×42.4 m block (centre offset -0.08,2.46 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 5.6 m / total 8.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): stepped portal piers, eagle/Thunderbird plaque, Deco pilasters/triangular parapets, window fours. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 94000481 Eufaula Armory
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/2/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: south portal with stepped piers, carved eagle/Thunderbird plaque, Art Deco pilasters/triangular parapets and window groupings of four are tiny/absent
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Barrel-roofed drill hall plus flat-roof admin section fits 120x140ft footprint (score 90) and rusticated sandstone suggested, but tall narrow hopper windows sparse in render.
Regression/detail check: Windows regular tall/narrow, no spurious dormers/chimney; portal/plaque detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/2.5/2.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: south portal with stepped piers, carved eagle/Thunderbird plaque, Art Deco pilasters/triangular parapets and window groupings of four are tiny/absent
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (stepped portal piers, eagle/Thunderbird plaque, Deco pilasters/triangular parapets, window fours). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
