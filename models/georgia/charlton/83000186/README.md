---
nrhp_ref: '83000186'
name: Hopkins, John M., Cabin
state: georgia
county: charlton
city: Folkston
address: SW of Folkston, off GA 121/23
gers_id: a7e7bded-e931-4db4-90c2-24da597f5050
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; assumptive identity 14.9m score 25.1, no road/name evidence
  (final judge: publishable only as held, no leaveOffMap)'
lon: -82.127911
lat: 30.739128
eave_height_m: 2.7
total_height_m: 5.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000186
sculpt: sculpt.py
anchor:
  lon: -82.127911
  lat: 30.739128
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000768a5583308854c05305a3923abd3e40768a5583308854c05018946934bd3e40c45be7df2e8854c05018946934bd3e40c45be7df2e8854c05305a3923abd3e40768a5583308854c05305a3923abd3e40
  bbox:
  - -82.127961
  - 30.739081
  - -82.127861
  - 30.739175
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; assumptive identity 14.9m score 25.1, no road/name
    evidence (final judge: publishable only as held, no leaveOffMap)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000186 — Hopkins, John M., Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

John M. Hopkins Cabin at Camp Cornelia: 30x24ft end-notched heart-pine log cabin on sleeper timbers/hexagonal blocks, gable roof (asphalt shingles, orig. cypress), shed roofs over open front porch and screen-enclosed rear porch, 20ft chimney up east side protruding ~3.5ft above ridge, four rooms. Photo 1 (front of cabin) viewed.
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `a7e7bded-e931-4db4-90c2-24da597f5050` v4, score 25.1, dist 14.9 m,
area 99.4 m², sources Microsoft ML Buildings.
Nearest candidate 14.9m, score 25.1, area 99.4m2, 9.6x10.4m bbox vs documented 9.1x7.3m cabin plus porches; next candidate 90m/352m2 rejected by size/distance. No road-name evidence in match data: assumptive, identity_held.
Anchor = footprint ring vertex-mean (-82.127911, 30.739128), never the NRHP point
(-82.12785335499996, 30.738946551000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.6×10.4 m frame (u at 180.0°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): lowered ridge 4.4→4.05 m, narrowed chimney 0.95→0.65 m and set top 5.15 m (~3.5 ft above ridge, per Section 7, resolving 20 ft vs silhouette), enlarged front/rear shed porches, deepened heart-pine log colour; identity still assumptive/unsure-match, footprint unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 2.7 m / total 5.15 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `wood` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 83000186 (independent judge j-ga9, separate from sculptor)

Scores: 3/3/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: assumptive identity (14.9 m, score 25.1, no road/name evidence) and an oversized east chimney/steep gable versus the low cabin in Photo 1
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Section 7 (30x24 ft log cabin, shed front/rear porches, 20 ft east chimney ~3.5 ft above ridge) + Photo 1 viewed. Porches, posts, log courses and chimney position are right, but chimney is too wide/tall in silhouette, roof pitch too steep, walls render pale rather than heart-pine logs, openings sparse. Footprint 99.4 m2/9.6x10.4 m is plausible only with porches and remains identity_held. Regression/detail: openings regular; chimney is the silhouette error, no dormers/signage documented.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3.5/3/3.5/3/2.5 = 3.1
Verdict: HELD
Largest discrepancy: assumptive identity (14.9 m, score 25.1, no road/name evidence) — geometry fix cannot cure the match
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Stage-5 fix verified vs stage-3: ridge lowered, east chimney narrowed with top ~3.5 ft above ridge per Section 7, front/rear shed porches enlarged, log courses/heart-pine colour deepened; low cabin silhouette now matches Photo 1. Regression/detail: openings sparse but regular; chimney is documented silhouette, no dormers/signage. Footprint 99.4 m2 plausible only including porches vs documented 30x24 ft cabin; publishable only as held with unsure-match flag.
