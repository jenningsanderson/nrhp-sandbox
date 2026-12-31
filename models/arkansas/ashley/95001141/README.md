---
nrhp_ref: '95001141'
name: Fisher, John P., House
state: arkansas
county: ashley
city: Portland
address: Jct. of AR 278 and Co. Rd. 50, W of Bayou Bartholomew Bridge
gers_id: 3006f177-1e50-499c-b540-6cab7fa2f90b
overture_version: 4
status: held
held_reason: 'identity held: assumptive/merged match, see README match decision'
lon: -91.53787688
lat: 33.23851495
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001141
sculpt: sculpt.py
anchor:
  lon: -91.53787688
  lat: 33.23851495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009f97e5466ce256c0e4f8a1d2889e4040ab14f18c6ce256c0a2a7b7f5899e4040ce716e136ee256c013ab50ee889e4040b05b5f7f6de256c0eb1d6e87869e4040fd99e6c26de256c0f1f44a59869e4040a40c665d6de256c015472fb4849e4040f99dcb796be256c03e6480fa859e40401053c7cf6be256c05672045f879e40406ae3e36e6be256c0afd172a0879e4040bd546ccc6be256c0de4fd724899e40409f97e5466ce256c0e4f8a1d2889e4040
  bbox:
  - -91.5379685
  - 33.2384248
  - -91.5378072
  - 33.2385852
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: assumptive/merged match, see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001141 — Fisher, John P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

c.1850 Greek Revival two-story I-house, braced cypress frame 42ft sills, brick piers, cypress weatherboard now vinyl siding same width, green composition gable roof, brick chimney centred each gable end. East front two-story projecting-gable porch, four tapered square columns each story separate, stick balustrades, wide entrance double doors/transom/sidelights (now single door), upstairs double porch doors sidelights, boxed cornice pediment flush siding, four-rank symmetrical fenestration taller first story 1/1 (orig 9/9 + 6/6), green shutters first story. Gable ends four windows flanking chimney per floor, rear west single-story enclosed shed. Photo detail porch columns/balustrade viewed. Photos PDF placeholder; plates in Text viewed.

## Match decision

Chosen GERS `3006f177-1e50-499c-b540-6cab7fa2f90b` v4, score 32.5, dist 7.5 m,
area 166.6 m², sources Microsoft ML Buildings. score 32.5, dist 7.5m, area 166.6m2, margin 32.5; nearest <=25m, diagonal footprint fits 12.8m I-house + porch/rear shed; assumptive identity_held=true. Frame u along facade SSE, v toward east front.
Anchor = footprint ring vertex-mean (-91.53787688, 33.23851495), never the NRHP point [-91.53795233499994, 33.23863249100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 6.4 m / total 9.2 m from story count and photo proportion.
Palette WALL [0.9, 0.88, 0.82, 1] ROOF [0.22, 0.38, 0.28, 1] ACCENT [0.18, 0.32, 0.24, 1] texture wood, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 95001141 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: east two-storey projecting-gable porch columns/balustrades are clustered and stick detail is weak, though porch form is correct
footprintProblem: none

Two-storey Greek Revival I-house, green gable roof, brick chimneys centred in each gable end, symmetrical four-rank fenestration, taller first storey, green shutters/accents and rear shed match Section 7/photo. Identity assumptive nearest but diagonal footprint fits I-house+porch+shed. Regression/detail: regular symmetrical windows, chimneys correct, no dormer/signage; porch column spacing is main refinement.
