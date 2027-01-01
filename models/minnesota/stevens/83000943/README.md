---
nrhp_ref: '83000943'
name: Morris Carnegie Library
state: minnesota
county: stevens
city: Morris
address: Nevada and 6th Sts.
gers_id: 308ec22e-29e3-4a96-8890-b2f98ba9457c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; merged footprint includes later museum addition
lon: -95.91790077
lat: 45.58580559
eave_height_m: 5.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000943.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000943.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000943
sculpt: sculpt.py
anchor:
  lon: -95.91790077
  lat: 45.58580559
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e53c08a6bffa57c0fdb6cc8ef9ca46402849d74cbefa57c0bd8bf7e3f6ca4640054eb681bbfa57c06e2af7a7f9ca46405e34bff5bcfa57c04f7ba587fcca464040a54a94bdfa57c09789c7eafbca464052f932acbdfa57c0bb31981afcca46409adcde24bcfa57c055f0259efdca464051df8d60befa57c00bbcee0802cb46400292fafcc1fa57c0bf44bc75feca464091dc50e7c0fa57c0f0164850fcca46401a78a4b0c1fa57c091faa188fbca464032a605d4c0fa57c03fd46cd4f9ca46401bdd9ca5bffa57c0cdfee5fffaca46400f1b7629bffa57c074b91c0afaca4640e53c08a6bffa57c0fdb6cc8ef9ca4640
  bbox:
  - -95.9180901
  - 45.5856595
  - -95.9176945
  - 45.5859996
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; merged footprint includes later museum addition
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000943 — Morris Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1905 Morris Carnegie Library, one-story rectangular brick (Menominee Hydraulic Press Brick), brick parapet over projecting cornice with modillions and acanthus leaves at four corners, central recessed entrance topped by pediment in cornice and name plate CARNEGIE flanked by two granite columns, front/side windows in groups of threes on slightly recessed plane, upper sash multiple-triangle pattern, relief brick banding/pilasters at corners and entrance sides with Bedford stone capitals/bases, stone water table, now Stevens County Historical Society museum.

## Match decision

Chosen GERS `308ec22e-29e3-4a96-8890-b2f98ba9457c` v2, score 37.0, dist 3.0 m,
area 613.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 37.0, dist 3.0m, area 613.9m2, margin 23.1, name Stevens County Historical Society & Museum (documented current use). Footprint is larger than 1905 block and includes later museum addition to north; historic block modelled as principal south mass, addition as lower secondary mass, footprint flagged too-big in report.
Anchor = footprint ring vertex-mean (-95.91790077, 45.58580559), never the NRHP point
(-95.91765712499995, 45.58574889300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at 35.1°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.9 m / total 7.0 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — stevens 83000943 Morris Carnegie Library

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 2.5/3/2.5/2/2 = 2.40
Verdict: HELD
Largest discrepancy: later museum addition in the footprint dominates the 1905 block and parapet/cornice/pediment identity is weak
footprintProblem: too-big

Critique: Massing/roof: one-story historic block with recessed central entrance is present, but the oversize secondary mass overwhelms it and brick parapet over projecting cornice barely reads. Openings/bays: front triple-window group is the best bay rhythm in the tranche, but the opposite front group and side triples are blank/sparse and basement windows missing. Features: two granite columns and steps present; modillions, acanthus corner leaves, CARNEGIE name plate, relief banding/pilasters and stone water table missing. Materials/color: Menominee brick renders beige. Footprint: name/current-use match is confident (37.0, 3.0 m) but 613.9 m2 polygon includes the later addition, so fit for the historic building is poor.
Regression/detail: triple windows are regular where present; pediment is a silhouette identity feature and is too weak; signage/name plate absent; no chimney/dormer documented.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
