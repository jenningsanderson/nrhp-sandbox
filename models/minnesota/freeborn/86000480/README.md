---
nrhp_ref: '86000480'
name: Clarks Grove Cooperative Creamery
state: minnesota
county: freeborn
city: Clarks Grove
address: Main St. E and Independence Ave.
gers_id: 9bcced57-64da-4fbe-939d-8e922b8aa18a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.32884817
lat: 43.76350333
eave_height_m: 8.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000480.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000480.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000480
sculpt: sculpt.py
anchor:
  lon: -93.32884817
  lat: 43.76350333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005a9c31cc095557c08fde701fb9e1454072deffc7095557c08d0e48c2bee14540352a70b20d5557c05d8aabcabee1454005a6d3ba0d5557c07ea7c98cb7e145409b3dd00a0c5557c0ae2b6684b7e145409b3dd00a0c5557c08fde701fb9e145405a9c31cc095557c08fde701fb9e14540
  bbox:
  - -93.328963
  - 43.763413
  - -93.328722
  - 43.763635
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000480 — Clarks Grove Cooperative Creamery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1927 Clarks Grove Cooperative Creamery, two-story 62x62ft square masonry, yellow/brown+rust wire-faced brick, yellow sandstone trim, symmetrical 3 unequal front bays / 5 bays sides, concrete slab, soldier-course foundation, dentilled cornice, continuous 2nd-story sills, pier caps, entry surround with lamp standards + name/date blocks, 6/6 upper windows with transoms, 3-part lower windows, double doors+transom+sidelights between stone buttresses, rear porte-cochere (later enclosed) (photo confirms flat parapet roof, flagpole).

## Match decision

Chosen GERS `9bcced57-64da-4fbe-939d-8e922b8aa18a` v4, score 36.6, dist 3.4 m,
area 413.6 m², sources Microsoft ML Buildings, evidence ['dist 3.4m'].
GERS 9bcced57 score36.6 dist3.4m area414m2 bbox19.4x24.5 vs documented 18.9x18.9m plus rear porte-cochere/addition; margin 8.3 over 144m2 neighbour, size convergence decisive.
Anchor = footprint ring vertex-mean (-93.32884817, 43.76350333), never the NRHP point [-93.32868077799998, 43.763527546000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×18.9 m block on footprint axes (u at 0°, front at +v, centre offset 0.46,2.2), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 8.4 m / total 9.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.62, 0.42, 0.3, 1], ROOF [0.32, 0.3, 0.3, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — freeborn 86000480 Clarks Grove Cooperative Creamery

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: front entry overlaps the centre front window and stone buttresses, lamp standards, entry surround and three-part/transom windows are absent
footprintProblem: none

Critique: Square two-story masonry block, flat parapet roof, three unequal front bays, five side bays, rear enclosed porte-cochere, name block, bands, steps, chimney and flagpole match text/photo. Yellow/brown/rust wire-faced brick variation, dentilled cornice, continuous sills and pier caps are simplified. Footprint 414 m2 includes rear addition vs 357 m2 main square. Regression/detail: side rhythm regular, flagpole is a pole not statue/spire.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
