---
nrhp_ref: '88003011'
name: Mahnomen City Hall
state: minnesota
county: mahnomen
city: Mahnomen
address: 104 W. Madison Ave.
gers_id: 69fd8e84-317a-4c70-9bca-91c51b5a68e4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.96918128
lat: 47.31406603
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003011
sculpt: sculpt.py
anchor:
  lon: -95.96918128
  lat: 47.31406603
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000571fb4c304fe57c0e4d132f735a847408a09c5b109fe57c0d39453f135a84740962aacaf09fe57c0b1cae08332a84740a9a10dc006fe57c004c93b8732a84740df41a2bf06fe57c0a550717731a84740ce80c4c004fe57c0648ff57931a84740571fb4c304fe57c0e4d132f735a84740
  bbox:
  - -95.9693417
  - 47.3140096
  - -95.9690401
  - 47.3141469
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn2 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003011 — Mahnomen City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1937 WPA reinforced-concrete building encased in random-coursed ashlar fieldstone, SW corner Main/Madison; modified L plan: two-story hipped-roof block (fire station below, council above), one-story hipped-roof former municipal liquor store at southeast (now library, pair of central doors flanked by large fixed windows, north wall three double-transom sets), three-story bell tower at north junction with north wooden door, tall narrow 14-light windows mid-level north/east, third-story bell openings steel-panelled 1984; CITY HALL raised letters on concrete lintel, four casements above entry, three small fixed windows second-story east, casements west, south elevation no openings; 1948 one-story west addition flush with facade, two-thirds as deep, stone facade reused, brick other walls, two north garage doors (one later enclosed); smooth concrete cornice tiers, belt course, wide concrete window/door surrounds imitating quoins. Photos 1,3,5 viewed.

## Match decision

Chosen candidate 0: score 36.1, dist 3.9 m, area 297.9 m2 (22.8x15.2 m L). The historic building's one-story east library wing is a separate Overture footprint (candidate 1, GERS 000d7c0b-9277-42db-9b91-0dd8dae92cd1, score 32.7, dist 22.0 m, area 153.1 m2, named Mahnomen Public Library); both footprints listed in FOOTPRINTS and wing modelled, primary GERS is candidate 0. Identity confident; footprint split across two GERS (one-of-several).
Anchor = footprint ring vertex-mean (-95.96918128, 47.31406603), never the NRHP point [-95.96929218499997, 47.314181329000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted masses at frame angle 0 deg per nomination/photos.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: cornices/bands, pediments/porch/chimneys/signage slabs as documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m from documented dimensions and photo proportion.
Palette WALL [0.42, 0.36, 0.3, 1], ROOF [0.34, 0.32, 0.3, 1], ACCENT [0.15, 0.17, 0.19, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — nomination text/photos (or MN SHPO nomination for Teien) were sufficient.

## Judge reviews

# Judge review — mahnomen 88003011

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/2/2.5/2.5 = 2.30
Verdict: HELD
Largest discrepancy: garage apparatus doors and stone tower detail weak; building split across two footprints
footprintProblem: one-of-several

Critique: L masses/tower present; openings sparse, stone generic beige. Detail: POLICE/fire signage absent.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
