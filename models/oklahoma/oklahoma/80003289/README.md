---
nrhp_ref: '80003289'
name: Pioneer Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 401 N. Broadway St.
gers_id: d7d3d3ae-a117-41f6-a92d-1d48d8c18718
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51500191
lat: 35.47119341
eave_height_m: 26
total_height_m: 27.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003289
sculpt: sculpt.py
anchor:
  lon: -97.51500191
  lat: 35.47119341
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f3d203d5f56058c0876066e954bc41406d1e87c1fc6058c0757fab2b55bc4140f0ce90e0fc6058c0b138f7b248bc4140400eefdef66058c0ffd53e7848bc4140c97eccbdf66058c0968224a24ebc4140d02a33a5f56058c01f0a0b934ebc414047ba55c6f56058c09a6cf24a48bc41407afd497cee6058c01760c4e347bc41407aa12534ee6058c04b5c227255bc414000259930f56058c051eb47d455bc41402fc03e3af56058c0bdd584fe53bc4140a6f0a0d9f56058c02211bf0754bc4140f3d203d5f56058c0876066e954bc4140
  bbox:
  - -97.5154344
  - 35.4709439
  - -97.5145388
  - 35.4713693
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003289 — Pioneer Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Seven-level limestone Sullivanesque; ground massive cut-stone columns/plate glass/two ornate entries, middle floors 2-5 vertical piers, paired windows, hexagonal piers, fifth arched windows with terra-cotta floral ornament, floors 6-7 with projecting terra-cotta cornice of intersecting circles.

## Match decision

Chosen GERS `d7d3d3ae-a117-41f6-a92d-1d48d8c18718` v1, score 35.4, dist 4.6 m,
area 3375.7 m², candidate name 'American Telephone and Telegraph', sources ['OpenStreetMap'].
Footprint merged with adjacent Telephone Building; modelled southern/eastern documented portion, flagged merged.
Anchor = footprint ring vertex-mean (-97.51500191, 35.47119341), never the NRHP point
(-97.51449722099994, 35.47112580400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.2×52.8 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 7 front bays, 6 side bays, 7 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,baseband,archtop); sign lettering not modelled.

Heights eave 26 m / total 27.2 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003289 Pioneer Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint merged per README match record; modelled portion/identity needs footprint verification
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Seven-level limestone Sullivanesque; ground massive cut-stone columns/plate glass/two ornate entries, middle floors 2-5 vertical piers, paired windows, hexagonal piers, fifth arched windows with terra-cotta floral ornament, floors 6-7 with projecting terra-cotta cornice of intersecting circles. Model: 1. Massing: footprint-rooted 29.2×52.8 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 7 front bays, 6 side bays, 7 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,baseband,archtop); sign lettering not modelled. Match: score 35.4, dist 4.6 m, area 3375.7 m², candidate name 'American Telephone and Telegraph', sources ['OpenStreetMap']. Footprint merged with adjacent Telephone Building; modelled southern/eastern documented portion, flagged merged. Anchor = footprint ring vertex-mean (-97.51500191, 35.47119341), neve Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (21 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint merged per README match record; modelled portion/identity needs footprint verification
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Seven-level limestone Sullivanesque; ground massive cut-stone columns/plate glass/two ornate entries, middle floors 2-5 vertical piers, paired windows, hexagonal piers, fifth arched windows with terra-cotta floral ornament, floors 6-7 with projecting terra-cotta cornice of intersecting Stage-5 fix components: arches, reveals (evidence-supported: arches, reveals; unsupported/generic: none); triangles 3036->3116, bbox [53.1, 27.2, 29.4]->[53.1, 27.2, 29.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
