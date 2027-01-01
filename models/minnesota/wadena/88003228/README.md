---
nrhp_ref: '88003228'
name: Wadena Fire and City Hall
state: minnesota
county: wadena
city: Wadena
address: 10 SE Bryant Ave.
gers_id: d9763b11-7429-4c4e-b001-d5e1dc757318
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.13652688
lat: 46.44019098
eave_height_m: 8.6
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003228
sculpt: sculpt.py
anchor:
  lon: -95.13652688
  lat: 46.44019098
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000014d2753cc1c857c0c4f4184053384740eda98bcabcc857c0a1e2ee62503847403c11c479b8c857c0004a8d1a5d3847402e9919ecbcc857c0b71b8ef85f38474014d2753cc1c857c0c4f4184053384740
  bbox:
  - -95.1367942
  - 46.4399532
  - -95.1362595
  - 46.4404288
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn6 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003228 — Wadena Fire and City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1912-13 two-story red-brick Renaissance Revival fire/city hall, flat concrete roof, crenelated parapet, central semicircular arch (1912 keystone), corner doors with concrete hoods + semicircular windows above, small flanking windows, concrete stringcourses, upper centre two pairs 1/1 sash in recessed panel + one east window, dentillated false cornice, herringbone frieze, open bell tower SW corner with flared pyramidal roof on four brick columns + festoons; east/rear stucco, east upper seven tall openings, west upper five sash. Photos pp.1,3 viewed.

## Match decision

Chosen GERS `d9763b11-7429-4c4e-b001-d5e1dc757318` v2, score 90.0, dist 0.0 m,
area 1096.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0m, area 1096.3m2, margin 77.7; 23.0x47.4m rectangle - much deeper than front block alone, modelled as front hall + lower rear extension filling footprint, flagged merged/deep.
Anchor = footprint ring vertex-mean (-95.13652688, 46.44019098), never the NRHP point
(-95.13653279199997, 46.44000198100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -25.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 8.6 m / total 14.2 m from nomination form and
photo proportion. Gaps/inference: Footprint depth 47.4m likely includes rear municipal extension/merged mass; rear modelled lower and plain (stucco) - judge footprint fit; tower placed front-left per photo (text SW corner). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — wadena 88003228

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/2/2/3 = 2.30
Verdict: HELD
Largest discrepancy: arched apparatus door and corner tower scale weak; rear mass generic
footprintProblem: none

Critique: Fire hall mass/tower present. Detail: bell tower is structure, correctly not statue; signage absent.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
