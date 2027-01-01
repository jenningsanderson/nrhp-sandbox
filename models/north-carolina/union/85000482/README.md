---
nrhp_ref: '85000482'
name: US Post Office--Monroe
state: north-carolina
county: union
city: Monroe
address: 407 N. Main St.
gers_id: f8a0c4f9-29aa-45a8-a75a-61cecd76bdba
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.55078350000001
lat: 34.98374166666667
eave_height_m: 8.6
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000482
sculpt: sculpt.py
anchor:
  lon: -80.55078350000001
  lat: 34.98374166666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000588e90813c2354c0027ff8f9ef7d41406743fe99412354c02098a3c7ef7d4140c74b3789412354c0cfd90242eb7d414055be6724422354c0ff5d9f39eb7d4140cc086f0f422354c0ccb8a981e67d4140179f02603c2354c07e1b62bce67d4140588e90813c2354c0027ff8f9ef7d4140
  bbox:
  - -80.550912
  - 34.983597
  - -80.55056
  - 34.983886
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d3f6c805-e608-42be-b1e0-4c968e8afead nc4
  judge_agent: e4794f6a-e495-4267-b29f-36df2de4d897 coordinator (did not sculpt; sculptor
    tranches nc4/nc5; respawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000482 — US Post Office--Monroe

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (NPS PDFs not digitized; substitute NARA nomination text read, no photos)

Cache-shared NPS Text/Photos PDFs are identical not-digitized placeholders.
Substitute nomination Section 7 text was read via National Archives search extract;
no nomination photos were viewed, so colors/details beyond text are inference.

1913 two-story seven-by-four-bay English-bond red brick Neoclassical federal post office on raised cut-ashlar basement; five central front bays under classical portico on Corinthian columns, 15/15 sash with segmental arches/keystones, limestone pilasters, urn/festoon stone panels, plain stone band + soldier course + dentil stone cornice + stone-capped blind parapet concealing low hip roof; side bays 8/8 in round-arched niches below, 4/4 above; sympathetic 1966 two-story south and northwest additions in lighter Flemish brick (inside chosen footprint). Front taken as east (+u, Main St) - flagged inference.

## Match decision

Chosen GERS `f8a0c4f9-29aa-45a8-a75a-61cecd76bdba` v2, score 90.0, dist 0.0 m,
area 941.8 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0m, area 941.8m2, margin 82.1 over next candidate; footprint includes 1966 additions so larger than 1913 seven-by-four-bay main block alone.
Anchor = footprint ring vertex-mean (-80.55078350000001, 34.98374166666667), never the NRHP point
(-80.55069316499998, 34.98375911000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.0×31.9 m block on footprint axes (u at -1.0°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/portico/steps as documented; lettering/ornament simplified.

Eave/parapet 8.6m, hip ridge 10.1m inferred from documented two stories on raised basement + low hip behind parapet; Overture height 7.48m not used. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 85000482

Judge: e4794f6a-e495-4267-b29f-36df2de4d897 coordinator (did not sculpt; sculptor tranches nc4/nc5; respawn unavailable). Independent of sculptor. Evidence: nomination text extract in building README (NPS Text/Photos not digitized, no photos viewed); render of candidate.gltf viewed. Regression/detail pass: window regularity acceptable where present; no statue/spire-type silhouette errors; chimneys/dormers checked against text.

Scores: 2.5/2.5/2.5/2.0/2.5 = 2.4
Verdict: HELD
Largest discrepancy: Point-in-footprint identity strong, but footprint includes 1966 additions, exposed hip roof contradicts blind parapet, portico sparse, beige not red brick. Text-only, no photos.
footprintProblem: too-big

Below pass bar (mean>=3.5, none<3, footprint>=3). Ships held with quality noted; fix rounds + independent re-judge owed next run (sculptor tranches ended, respawn unavailable this run).
