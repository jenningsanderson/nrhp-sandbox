---
nrhp_ref: '83002126'
name: Walker House
state: oklahoma
county: pottawatomie
city: Shawnee
address: 1801 N. Broadway
gers_id: 22a8a46e-905f-41f4-8e55-2c3c0af519b3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.92341615
lat: 35.35077123
eave_height_m: 8.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002126
sculpt: sculpt.py
anchor:
  lon: -96.92341615
  lat: 35.35077123
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b134f0a31a3b58c0c1a09630e4ac41404d614ac9173b58c014cd0358e4ac4140e2372adc173b58c0c57f70f4e7ac4140460bd0b61a3b58c0dd932ccce7ac4140b134f0a31a3b58c0c1a09630e4ac4140
  bbox:
  - -96.9235055
  - 35.3507138
  - -96.9233268
  - 35.3508287
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002126 — Walker House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held size-reassigned. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1898 Queen Anne Walker House ~50x60 ft, 2.5 stories, 2.5-story conical-roofed tower fish-scale/diamond shingles triple windows all floors, carved brackets eaves, clapboard, top gables arched/square windows, single sash second floor, three porches (front west Tuscan columns open rail, south side, east back screened), south bay window. Photo: SW tower, wraparound porch, shingled tower.

## Match decision

Chosen GERS `22a8a46e-905f-41f4-8e55-2c3c0af519b3` v4, score 15.9, dist 24.1 m,
area 192.8 m², sources Microsoft ML Buildings. chosen score15.9 dist24.1 area192.8 15.8x12.2m; nearest 89.4m2 rejected garage/outbuilding, 290.3m2 east rejected; size vs nomination 15.2x18.3m incl porches; identity_held size-reassigned.
Anchor = footprint ring vertex-mean (-96.92341615, 35.35077123), never the NRHP point
(-96.92313761299994, 35.35097794700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.2×12.7 m block on footprint axes
   (u at 0°, centre offset 0,0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.0 m / total 13.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: fish-scale shingle rings on tower cone, larger brackets/porch columns/roofs, stained-glass discs. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 83002126 Walker House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: identity_held size-reassigned (score 15.9, 24.1m); fish-scale tower shingles, carved brackets, three porches and stained-glass lights barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Queen Anne cottage with 2.5-storey conical tower, multi-gables, porch and bay present in form. Identity risk dominates.
Regression/detail check: Tower conical roof correct, dormer/gable windows regular, chimney present, no spurious spire.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: identity_held size-reassigned (score 15.9, 24.1m); fish-scale tower shingles, carved brackets, three porches and stained-glass lights barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (fish-scale shingle rings on tower cone, larger brackets/porch columns/roofs, stained-glass discs). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
