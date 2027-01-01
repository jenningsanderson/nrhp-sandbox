---
nrhp_ref: '85001763'
name: Roseau County Courthouse
state: minnesota
county: roseau
city: Roseau
address: 216 Center St., W.
gers_id: db48ac7e-b2bf-4857-9645-399b27e726a8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.7655709
lat: 48.8459552
eave_height_m: 7.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001763.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001763.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001763
sculpt: sculpt.py
anchor:
  lon: -95.7655709
  lat: 48.8459552
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bef3305901f157c087e123624a6c48409474835701f157c0c5c9fd0e456c484079fdeec2fbf057c018c85812456c48406ddc07c5fbf057c0dadf7e654a6c4840bef3305901f157c087e123624a6c4840
  bbox:
  - -95.7657073
  - 48.8458575
  - -95.7653663
  - 48.8460204
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 1.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn5 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001763 — Roseau County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1913 two-story rectangular brick courthouse (Lignell and Loebeck) capped by a simple hipped roof, 1/1 double-hung sash, front windows grouped in pairs across five bays separated by simple two-story brick pilasters with Ionic capitals, side single windows in two-story recessed vertical panels, original arched recessed doorway modified by a one-story entrance section added 1968; photo shows 'ROSEAU COUNTY COURTHOUSE' lettering below the eave, entrance canopy, two small roof chimneys/vents and a light-coloured hip roof over dark brick. Nomination photo viewed.

## Match decision

Chosen GERS `db48ac7e-b2bf-4857-9645-399b27e726a8` v2, score 90.0, dist 0.0 m,
area 451.8 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in-footprint, area 451.8m2, sole plausible candidate; footprint 25.0x18.0m fits the five-bay front. Front taken as the south long facade (Center St side); orientation flag - nomination photo does not state direction.
Anchor = footprint ring vertex-mean (-95.7655709, 48.8459552), never the NRHP point
(-95.76556526799999, 48.84593468400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, u -10.0..15.0 m, v -10.8..7.2 m about anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 7.6 m / total 9.8 m from nomination form, documented
dimensions and photo proportion. Gaps/inference: Front orientation assumed south, 1968 entrance section simplified to canopy/door within footprint, lettering as band, side panel rhythm inferred. Unseen elevations
follow the documented rhythm. Mapillary not used — nomination evidence was sufficient.

## Judge reviews

# Judge review — roseau 85001763

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2.5/2/1.5/3.5 = 2.50
Verdict: HELD
Largest discrepancy: dark brick rendered beige; entrance/signage weak
footprintProblem: none

Critique: 2-story hip block, regular-ish openings. Detail: X window artifacts.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
