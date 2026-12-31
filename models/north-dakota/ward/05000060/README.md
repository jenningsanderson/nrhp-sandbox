---
nrhp_ref: '05000060'
name: Our Savior's Scandinavian Lutheran Church
state: north-dakota
county: Ward
city: Coulee
address: 1 mi. N of NM 50 and 0.25 mi. W of Ward Cty Hwy 1
gers_id: 5c0a9da0-ce41-476b-ad6d-41b967aa58b6
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Octagonal steeple/spire/weathervane
  now read; nave windows sparse and fanlight doors weak.
lon: -102.13514766666667
lat: 48.560392666666665
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000060
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Octagonal steeple/spire/weathervane
    now read; nave windows sparse and fanlight doors weak.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -102.13514766666667
  lat: 48.560392666666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bc581822a78859c05ef23ff9bb474840bc581822a78859c0a6d24f38bb474840f7562426a88859c0a6d24f38bb474840f7562426a88859c0959ba8a5b947484065a9f57ea38859c0959ba8a5b947484065a9f57ea38859c05ef23ff9bb474840bc581822a78859c05ef23ff9bb474840
  bbox:
  - -102.135263
  - 48.560353
  - -102.134979
  - 48.560424
publishable: false
---

# 05000060 — Our Savior's Scandinavian Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Our Saviors Scandinavian Lutheran 1907 single-story wood-frame vernacular front-gabled church, vestibule tower front west with pyramidal skirting octagonal steeple eight gable-roofed round-arch openings bell weathervane, slightly narrower hip-roofed east section, cloak-room addition south of vestibule, wood clapboard, wood/asphalt shingle roof, stone perimeter foundation, brick chimney NE gable, tripartite fanlight double doors. Section 7 read; Photos PDF fetched.

Chosen GERS `5c0a9da0-ce41-476b-ad6d-41b967aa58b6` v4, score 0.0, dist 445.9m,
area 152.6m2, sources ['Microsoft ML Buildings']. Identity: reassigned: sole 153m2 23x8m footprint at church/cemetery location; GIS point offset, nearest candidate 258m rejected; held.
Status: held pending judge. Held: reassignment: sole footprint at nomination location (GIS point ~400m off), held.
Anchor = footprint ring vertex-mean (-102.13514766666667, 48.560392666666665), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.4m, total 7.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Octagonal steeple with eight gable-roofed round-arch openings/bell/weathervane reduced to plain cone; fanlight doors weak. Stage-5 fix: octagonal steeple stage with round-arch openings on four faces, pyramidal skirting, eight-sided spire and weathervane replacing plain cone; tripartite fanlight doors and stone foundation band. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
