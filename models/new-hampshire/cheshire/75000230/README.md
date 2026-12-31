---
nrhp_ref: 75000230
name: Walpole Academy
state: new-hampshire
county: cheshire
city: Walpole
address: Main St.
gers_id: 8e91ee1b-b670-440d-ba3e-903e410fcb9c
overture_version: 4
status: finished
lon: -72.42474935
lat: 43.07807195
eave_height_m: 7.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000230
sculpt: sculpt.py
anchor:
  lon: -72.42474935
  lat: 43.07807195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ab274e49311b52c07d355195008a45408737c6a9311b52c0c67df502fd894540fb777de62c1b52c0a9c6a6f0fb8945401f6805862c1b52c0607e0283ff894540ab274e49311b52c07d355195008a4540
  bbox:
  - -72.4249062
  - 43.0780011
  - -72.4245925
  - 43.0781428
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000230 — Walpole Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1831 Greek Revival 3-bay prostyle temple, Doric portico, pediment semicircular louvered fan, triglyph entablature, octagonal arcaded cupola square base+semicircular dome, flushboard facade/clapboard sides, 6/6 sash shutters, fan over paneled door, later rear extension. Photo viewed front-on.

## Match decision

REASSIGNED confident identity: rejected top 51064475 unnamed irregular 307m2 dist20m and 47704857 Bridge Memorial Library; chosen 8e91ee1b named 'Walpole Historical Society' 288.6m2 dist91.8m — nomination: academy acquired by Walpole Historical Society 1950 as museum, rectangular 24x12.4m temple plan. NRHP point offset.
Chosen GERS `8e91ee1b-b670-440d-ba3e-903e410fcb9c` v4, score 14.6, dist 91.8 m,
area 288.6 m², name Walpole Historical Society, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-72.42474935, 43.07807195), never the NRHP point
(-72.42516043399996, 43.078948625000066).

## Model / stages / heights

1. Massing: footprint-rooted main block/roof form per nomination (u at -9°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/columns/steps, cupola/tower as documented.

Heights eave 7.5 m / total 14.5 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm; gaps flagged
in match decision. Mapillary not used — NPS text/photos were sufficient
(Hutchinson photos are in its Text PDF; its Photos PDF is not digitized).

## Judge reviews

# Judge review — 75000230 Walpole Academy
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Replace pointed cone cupola cap with the documented semicircular dome and add shutters/triglyphs.
footprintProblem: none
Three-bay prostyle temple massing, pedimented portico on four Doric columns, fanlight in pediment and rear extension match nomination/photo; model fills the named footprint bbox exactly.
Front/side window rhythm is regular and plausible; louvered shutters, triglyph entablature and door fan are not modelled.
Octagonal arcaded cupola on square base is present but capped by a cone rather than semicircular dome.
White flushboard/clapboard palette correct; reassigned match to named Walpole Historical Society footprint is convincing.
