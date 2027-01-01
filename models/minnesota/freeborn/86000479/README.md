---
nrhp_ref: '86000479'
name: Lodge Zare Zapadu No. 44
state: minnesota
county: freeborn
city: Hayward
address: CH 30
gers_id: 28580794-ff4e-4664-8003-a36baa3c5ea7
overture_version: 4
status: finished
held_reason: null
lon: -93.16954913
lat: 43.60829005
eave_height_m: 6.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000479
sculpt: sculpt.py
anchor:
  lon: -93.16954913
  lat: 43.60829005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000748de090d74a57c00badf314decd4540f5143944dc4a57c0e2ff33efddcd4540063b0f38dc4a57c0668e9bd0dacd454050132285d74a57c0903b5bf6dacd4540748de090d74a57c00badf314decd4540
  bbox:
  - -93.169694
  - 43.6082402
  - -93.1694043
  - 43.6083399
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000479 — Lodge Zare Zapadu No. 44

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Bohemian Brick Hall (Lodge Zare Zapadu No.44), yellow brick, no basement, 1.5 stories with 2-story front + mezzanine, plain functional hall with rear stage, slightly gabled roof appearing flat from front, 5 high windows each lateral wall + south door, symmetrical front: double door flanked by windows, 3 windows above, stone heads/sills, elaborately corbelled brick cornice/parapet, 4 brick piers dividing facade in 3 bays, carved name/date block (photo, scaffolding, confirms).

## Match decision

Chosen GERS `28580794-ff4e-4664-8003-a36baa3c5ea7` v4, score 39.5, dist 0.5 m,
area 244.9 m², sources Microsoft ML Buildings, evidence ['dist 0.5m'].
GERS 28580794 score39.5 dist0.5m area245m2 bbox23.4x11.0 (long hall, east front); margin 33.6.
Anchor = footprint ring vertex-mean (-93.16954913, 43.60829005), never the NRHP point [-93.16946632299994, 43.60823922800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0×23.4 m block on footprint axes (u at -90°, front at +v, centre offset 0.0,-0.0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 6.4 m / total 7.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.78, 0.62, 0.38, 1], ROOF [0.32, 0.3, 0.3, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — freeborn 86000479 Lodge Zare Zapadu No. 44

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/4/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: corbelled brick cornice/parapet detail and carved name/date lettering are simplified to piers, band and blank block
footprintProblem: none

Critique: Yellow-brick long hall, slightly gabled roof behind a two-story front parapet, four facade piers/three bays, symmetrical double door flanked by windows with three above, five high windows on each lateral wall and south door match text/photo closely. Regression/detail: openings regular and symmetrical, no chimney/dormer/signage lettering invented.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
