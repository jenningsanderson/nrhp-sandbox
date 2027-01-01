---
nrhp_ref: '71000619'
name: Monroe City Hall
state: north-carolina
county: union
city: Monroe
address: 102 W. Jefferson St.
gers_id: 09ebd416-1a67-41c1-bade-4630120c705a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest <=25m score 31.7<34; west wing not in footprint
lon: -80.54966597500001
lat: 34.9834799
eave_height_m: 9.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000619.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000619.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000619
sculpt: sculpt.py
anchor:
  lon: -80.54966597500001
  lat: 34.9834799
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000899f5ad82e2354c00839efffe37d41408f8d40bc2e2354c0fe68931ee17d41403dddd49b2c2354c0f28cc756e17d4140014f5ab82c2354c0fc5c2338e47d4140899f5ad82e2354c00839efffe37d4140
  bbox:
  - -80.5497342
  - 34.9834326
  - -80.5495977
  - 34.9835272
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest <=25m score 31.7<34; west wing not in
    footprint
  sculptor_agent: d3f6c805-e608-42be-b1e0-4c968e8afead nc4
  judge_agent: e4794f6a-e495-4267-b29f-36df2de4d897 coordinator (did not sculpt; sculptor
    tranches nc4/nc5; respawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000619 — Monroe City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (NPS PDFs not digitized; substitute NARA nomination text read, no photos)

Cache-shared NPS Text/Photos PDFs are identical not-digitized placeholders.
Substitute nomination Section 7 text was read via National Archives search extract;
no nomination photos were viewed, so colors/details beyond text are inference.

1847-48 three-story Flemish-bond brick former county jail/city hall, gable roof, interior end chimneys, south front three bays with slightly projecting one-bay pedimented center pavilion, brick cornice carrying around, each ground bay an entrance (east in wide segmental arch, center with sidelights/transom, west with transom), upper 2/2 sash (3rd-floor rear 6/6) with stone sills/architraves diminishing upward, pedimented east/west ends, two-story 20th-c. west wing (not in chosen footprint, flagged).

## Match decision

Chosen GERS `09ebd416-1a67-41c1-bade-4630120c705a` v2, score 31.7, dist 8.3 m,
area 115.9 m², sources OpenStreetMap, Microsoft ML Buildings. score 31.7, dist 8.3m, area 115.9m2, margin 11.9 over 506m2 western neighbour; nearest <=25m assumptive match flagged identity_held (score<34, footprint may be main block only, west wing in adjacent footprint). 11.9x10.5m fits three-bay front/two-room-deep plan.
Anchor = footprint ring vertex-mean (-80.54966597500001, 34.9834799), never the NRHP point
(-80.54952447299996, 34.983395388000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.9×10.5 m block on footprint axes (u at 3.0°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/portico/steps as documented; lettering/ornament simplified.

Eave 9.6m/total 12.4m inferred from documented three stories + gable proportion; no Overture height used (5.96m inconsistent with 3 stories). Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 71000619

Judge: e4794f6a-e495-4267-b29f-36df2de4d897 coordinator (did not sculpt; sculptor tranches nc4/nc5; respawn unavailable). Independent of sculptor. Evidence: nomination text extract in building README (NPS Text/Photos not digitized, no photos viewed); render of candidate.gltf viewed. Regression/detail pass: window regularity acceptable where present; no statue/spire-type silhouette errors; chimneys/dormers checked against text.

Scores: 3.0/2.5/2.5/2.0/2.5 = 2.5
Verdict: HELD
Largest discrepancy: Three-story gable block with arched entry, but beige not Flemish-bond brick, centre pavilion weak, documented west wing missing (adjacent footprint). Text-only, no photos.
footprintProblem: too-small

Below pass bar (mean>=3.5, none<3, footprint>=3). Ships held with quality noted; fix rounds + independent re-judge owed next run (sculptor tranches ended, respawn unavailable this run).
