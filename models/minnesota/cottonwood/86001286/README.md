---
nrhp_ref: '86001286'
name: Chicago, St. Paul, Minneapolis, and Omaha Depot
state: minnesota
county: cottonwood
city: Westbrook
address: Fourth St. at First Ave.
gers_id: 97ff5fbc-4360-40ae-bc73-24b8f352dd0a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; identity_held: chosen score 33.4 after rejecting merged strip'
lon: -95.43530918
lat: 44.03975558
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001286
sculpt: sculpt.py
anchor:
  lon: -95.43530918
  lat: 44.03975558
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006d510bcad9db57c0d61643de17054640e110058edfdb57c012a5bdc11705464082dab97adfdb57c02578431a150546404f2157ead9db57c0908a5af5140546406d510bcad9db57c0d61643de17054640
  bbox:
  - -95.4355197
  - 44.0397021
  - -95.4351678
  - 44.0397909
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; identity_held: chosen score 33.4 after rejecting merged
    strip'
  sculptor_agent: mn3 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001286 — Chicago, St. Paul, Minneapolis, and Omaha Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed)

Single-story frame depot c.1900 measuring approximately 24x70 ft, north of former main-line track, west side fronts First Avenue, simple hipped roof with rolled asphalt deeply overhung with large brackets under eaves, shiplap siding; eastern end passenger waiting room/agent office, western end freight depot separated by agent/telegraph office, three loading docks (main line, siding north, First Avenue), large windows south and east in passenger area. Photo 1 viewed: west freight end with large door, long south side, hip roof, two brick chimneys, brackets.

Evidence quality: NPS Text + Photos PDFs fetched to cache-mn3 and read/viewed
(Section 7/description text extracted, photo pages rendered and viewed).
Mapillary not used — NPS text/photos were sufficient for form; colours from
nomination text where stated, otherwise photo tone/inference flagged below.

## Match decision

REJECTED top candidate cee3c1a7 score 90.0 area 1249.0 m2: 111.7x14.6 m strip, five times nomination 24x70 ft (7.3x21.3 m, 156 m2) - merged/platform strip, wrong building as a whole. Chosen second candidate 97ff5fbc score 33.4, dist 6.6 m, area 261.5 m2, 28.2x9.8 m E-W rectangle immediately south; model sized to nomination 21.3x7.3 m centred in footprint (footprint likely includes dock/platform). identity_held: score just below 34, assumptive nearest-defensible match.
Chosen GERS `97ff5fbc-4360-40ae-bc73-24b8f352dd0a` v2, score 33.4, dist 6.6 m,
area 261.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-95.43530918, 44.03975558), never the NRHP point
(-95.43539405599995, 44.03984825300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/awning/steps, signs/crosses/
   statue as documented; lettering not modelled.

Heights eave 3.6 m / total 5.6 m from nomination description and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.45, 0.36, 0.28, 1] /
ROOF [0.25, 0.25, 0.26, 1] / ACCENT [0.14, 0.15, 0.16, 1], texture clapboard.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — cottonwood 86001286

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/2.5/2.5/2.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: chosen footprint includes dock/platform; openings sparse
footprintProblem: too-big

Critique: Long hip-roof depot, chimneys present. Detail: eave brackets/signage absent.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
