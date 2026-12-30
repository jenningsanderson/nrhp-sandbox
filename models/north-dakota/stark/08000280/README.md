---
nrhp_ref: 08000280
name: 'Elks Club and Store Building--Dickenson Lodge #1137'
state: north-dakota
county: Stark
city: Dickinson
address: 103 1st Ave. W.
gers_id: 63027f19-334a-4062-87ca-8c7443b50f86
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; 3+7+3 divisions,
  quoins, diamonds, modillions and storefronts now read, but assumptive identity caps footprint and mean
  stays below bar.
lon: -102.78429314
lat: 46.87989338
eave_height_m: 12.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000280
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; 3+7+3 divisions,
    quoins, diamonds, modillions and storefronts now read, but assumptive identity caps footprint and
    mean stays below bar.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -102.78429314
  lat: 46.87989338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ac8c463e2fb259c013f9895ea1704740cdee247d35b259c02a7dd756a270474056e938c835b259c0973f3ad09e70474035875a892fb259c0ebfb15d79d704740ac8c463e2fb259c013f9895ea1704740
  bbox:
  - -102.7845326
  - 46.8798169
  - -102.7841335
  - 46.8799542
publishable: false
---

# 08000280 — Elks Club and Store Building--Dickenson Lodge #1137

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Elks Club and Store Building, Dickinson Lodge #1137 (1913), 103 1st Ave W. Section 7 read (Photos not digitized): 3-story flat-roof brick block, buff Dickinson brick primary east+south facades, limestone sill course 2nd story, modillioned galvanized cornice above 3rd, quoins corners/intermediate south, 2nd-story flat-arch limestone lintels keystones, 3rd taller round-arched recessed panels continuous sill, diamond limestone accents, lodge entry east facade north end recessed brick pilasters+limestone columns, storefronts east+south ground, south upper windows 3+7+3 divisions.
Match: assumptive: nearest 10.8m score 29.2 (<34); 30.4x15.2m block at 103 1st Ave W, held.
Chosen GERS `63027f19-334a-4062-87ca-8c7443b50f86` v2, score 29.2, 10.8m from
NRHP point, 352.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-102.78429314, 46.87989338), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.6m, total 13.6m. Eave 12.6m/cornice 13.6m from 3-story form.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

South upper windows rebuilt as the documented 3+7+3 divisions; alternating-block quoins at corners/intermediate points, diamond limestone accents, denser modillion brackets and storefront piers added; north rear regular sash completed; buff brick explicit; centred on footprint extent. Assumptive match remains as judged. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
