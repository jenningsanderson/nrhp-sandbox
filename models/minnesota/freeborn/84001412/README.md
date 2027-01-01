---
nrhp_ref: '84001412'
name: Albert Lea City Hall
state: minnesota
county: freeborn
city: Albert Lea
address: 212 N. Broadway Ave.
gers_id: 288ac0b5-6e09-4944-9419-d3dde1579f06
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: 1664m2 merged footprint vs 503m2 historic strip'
lon: -93.36910643
lat: 43.65034902
eave_height_m: 9.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001412
sculpt: sculpt.py
anchor:
  lon: -93.36910643
  lat: 43.65034902
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000095449b88a35757c0719417f439d345405fa40689a35757c02517aded37d345409ec3c6069c5757c0d21852ea37d345403fa484059c5757c0f3f631303cd34540ce1951da9b5757c0f3f631303cd3454004bae5d99b5757c0b7bea3213ed3454092b9e81a9c5757c04b7e7a223ed34540fef9111a9c5757c049e29b5c42d34540c2ca57b89b5757c049e29b5c42d34540f86aecb79b5757c04774cfba46d3454083f0b270a35757c071f37cbc46d3454018b08971a35757c0e522635a40d345406b6c6578a25757c050638c5940d3454036ccd078a25757c0aadc9fe63fd34540f616c5619f5757c0151dc9e53fd34540f616c5619f5757c09977e62f3ed34540ddb17d6da25757c0c2f693313ed345407171546ea25757c0dcd440f339d3454095449b88a35757c0719417f439d34540
  bbox:
  - -93.3693564
  - 43.6501439
  - -93.3688793
  - 43.6505962
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: 1664m2 merged footprint vs 503m2 historic
    strip'
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001412 — Albert Lea City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1903 Romanesque Revival city hall 44ft wide x ~123ft long, two stories on N Broadway (three exposed at rear slope), pressed brick, stone arches with granite columns, glazed enamel brick above 2nd-floor windows; original arch and stately bell tower removed 1956 (historic photo shows arched fire-hall openings, paired arched upper windows, corner tower - tower NOT modelled as removed).

## Match decision

Chosen GERS `288ac0b5-6e09-4944-9419-d3dde1579f06` v2, score 90.0, dist 0.0 m,
area 1663.6 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in GERS 288ac0b5 score90 area1664m2 is merged with adjacent city-hall complex (documented footprint ~503m2); historic 13.4x37.5m strip modelled inside merged outline, footprintProblem too-big expected. Identity held.
Anchor = footprint ring vertex-mean (-93.36910643, 43.65034902), never the NRHP point [-93.36910776099995, 43.650401731000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×37.5 m block on footprint axes (u at 90°, front at +v, centre offset -8,0.92), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 9.2 m / total 11.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.58, 0.36, 0.28, 1], ROOF [0.32, 0.3, 0.3, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — freeborn 84001412 Albert Lea City Hall

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + historic NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3/3.5/2.5/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint 1,664 m2 is merged with the adjacent complex vs documented ~503 m2 historic strip modelled inside it; front paired arched windows are single wide arches
footprintProblem: too-big

Critique: Long 13.4x37.5 m pressed-brick block, three large front arched openings, arched side windows, band and date block follow Section 7; bell tower and original arch correctly not modelled (removed 1956, historic photo notwithstanding). Granite columns, glazed enamel brick, front parapet/gable silhouette and rear three-story slope exposure are absent/weak. Regression/detail: openings regular, no tower/statue reintroduced without current evidence.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
