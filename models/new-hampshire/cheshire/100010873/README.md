---
nrhp_ref: 100010873
name: Keene Unitarian Universalist Church
state: new-hampshire
county: cheshire
city: Keene
address: 69 Washington St.
gers_id: 5d73470e-5cee-4569-8933-1c1e0f139f8d
overture_version: 2
status: held
lon: -72.27668120909091
lat: 42.93603986363637
eave_height_m: 7.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010873.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010873.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010873
sculpt: sculpt.py
anchor:
  lon: -72.27668120909091
  lat: 42.93603986363637
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000002194f771b41152c0b336d77ad0774540a475afeeb31152c07506465ed6774540b4eed57db61152c07af18f08d777454031242713b71152c0b969d894d077454052167431bc1152c00c06d7dcd1774540cf4bc5c6bc1152c07fe7cd97cd774540cd64ee10b51152c003b8b475cb774540926346d3b41152c0628ca3cdcc774540ac3022f6ae1152c0a40ba0cecb7745409bae27baae1152c025688297cf774540a51fc319b21152c02a25ba1dd07745402194f771b41152c0b336d77ad0774540
  bbox:
  - -72.277147
  - 42.9358966
  - -72.2762895
  - 42.9362498
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010873 — Keene Unitarian Universalist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text+Photos NOT digitized (placeholder PNG). Web evidence read: Keene UU Church 1894 by Edwin J. Lewis Jr., Late Gothic/Tudor Revival, sanctuary + attached parish hall ell built simultaneously, granite walls/buttresses (Roxbury granite foundation+first story rough-cut), stucco/false timbering gable ends, diamond-pane leaded glass, numerous gabled dormers, crenelated granite corner bell tower on gablefront facade with Paul Revere bell, green slate roof, 1960 rear education wing. Longer than wide for plot.

## Match decision

Top candidate 5d73470e score90.0 dist0 point-in-footprint area1224m2; Washington Park Apartments and Grace UMC candidates rejected by name/distance. Footprint spans sanctuary+parish hall+1960 wing. Identity: confident (point-in-footprint). Chosen GERS `5d73470e-5cee-4569-8933-1c1e0f139f8d` v2,
score 90.0, dist 0.0 m, area 1223.5 m², sources
OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.2766812, 42.9360399), never the NRHP point
(-72.27681288699995, 42.93599912900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at 0° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 7.4 m / total 12.2 m. Eave 7.4m/total 12.2m roof, crenelated tower to 15.5m, from Gothic church form; no Overture height used.

Stage 5 (fix, = candidate): wings refit to footprint zones -- sanctuary west, parish hall + crenelated tower in north lobe, 1960 education wing east lower with rectangular windows; stucco (trim) gable ends with false-timber strips, dark granite first-story band with string course, larger dormers. Span now ~68x37m vs 70x39m outline.

## Judge reviews

# Judge review — 100010873 Keene Unitarian Universalist Church
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Model underfills the 1224m2 complex (~54x28m in a 70x39m outline) with generic parish/education wings — refit wings to footprint and add stucco/false-timber gable ends.
footprintProblem: complex
Crenelated corner bell tower, green slate gable roofs, buttresses, dormers and Gothic windows capture the documented silhouette; identity is point-in-footprint.
Nomination is not digitized, so sanctuary/parish-hall/1960-wing proportions and window counts are unverified and overly uniform.
Diamond-pane leaded glass, rough-cut granite first story and Tudor gable treatment are absent; dormers are token-sized.
Detail pass: tower crenellation is correct (not a spire), but wing massing is the largest error.

## Re-judge after stage 5
Re-judge scores: 4/3/4/2/3 = 3.20
Verdict: HELD
Largest discrepancy: Granite first-story band is modelled in green slate roof material — recolour to rough-cut gray granite; wing-zone proportions and window counts remain unverified (nomination not digitized).
footprintProblem: complex
No net improvement vs prior 3.20: wings refit to ~68x36m of the 70x39m outline, larger dormers, stucco/false-timber gable ends and rectangular 1960-wing windows improve massing/features, offset by the green-base materials regression.
Crenelated tower silhouette (not a spire), buttresses and Gothic sanctuary windows remain correct; diamond-pane leaded glass is still absent.
