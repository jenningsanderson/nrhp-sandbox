---
nrhp_ref: '88003010'
name: Commercial Hotel
state: minnesota
county: wadena
city: Wadena
address: Jefferson St. South
gers_id: 614aafbe-a1b4-4867-99f4-13622c9b00fc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.13786342
lat: 46.43938338
eave_height_m: 11.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003010
sculpt: sculpt.py
anchor:
  lon: -95.13786342
  lat: 46.43938338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004208c897d0c857c0d5c3e1163d3847407dd8c177d1c857c0ecbdf8a23d3847406cb587bdd0c857c05ce333d93f384740b7e402e1d4c857c01459106f42384740aa5e23eed6c857c070743a353c38474059ff42ead1c857c00c457012393847404208c897d0c857c0d5c3e1163d384740
  bbox:
  - -95.1381183
  - 46.4392417
  - -95.1377315
  - 46.4395274
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn6 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003010 — Commercial Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1885 three-story five-bay red-brick Commercial Queen Anne hotel, stone foundation, recessed central entry with fanlight/sidelights, display windows with transoms, wooden HOTEL marquee, 1/1 sash (four 2nd-floor, five 3rd-floor front), corbeled cornice/pilasters, central gable projection with HOTEL stone, ca.1925 three-story rear brick addition, many side sash (10-14/floor). Photos p.1 viewed (front, fire-escape balcony).

## Match decision

Chosen GERS `614aafbe-a1b4-4867-99f4-13622c9b00fc` v4, score 90.0, dist 0.0 m,
area 562.0 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0m, area 562.0m2, margin 63.3 over 2231m2 neighbour; L-shaped footprint = 14.9m five-bay front block + set-back east/rear addition, fits text.
Anchor = footprint ring vertex-mean (-95.13786342, 46.43938338), never the NRHP point
(-95.13781258799997, 46.43943806000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 65.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 11.0 m / total 12.6 m from nomination form and
photo proportion. Gaps/inference: Flat composition roof inferred behind parapet (roof material composition, form not stated); side window counts compressed to 9/floor/side; marquee lettering not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — wadena 88003010

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/3.5/2/2/3 = 2.70
Verdict: HELD
Largest discrepancy: HOTEL signage, balcony/fire escape and brick corbelled parapet absent
footprintProblem: none

Critique: 3-story block, regular tall openings. Detail: parapet pediment weak.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
