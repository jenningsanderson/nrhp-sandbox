---
nrhp_ref: '79003640'
name: Nash-Swindler House
state: oklahoma
county: muskogee
city: Fort Gibson
address: Maple and Jackson Sts.
gers_id: 94b9ae30-6d7f-4dfd-8787-72b140d78cf0
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest 11.5m assumptive'
lon: -95.24833642
lat: 35.7967463
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003640
sculpt: sculpt.py
anchor:
  lon: -95.24833642
  lat: 35.7967463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000387870c1e3cf57c07e13af57fde54140c6a2e9ece4cf57c0732376b7fce54140434e0416e5cf57c0d23f1c7ffde541400114234be6cf57c0b41204d9fce54140f623eaaae5cf57c0f1da00c7f9e54140791f4773e4cf57c0a4c7ef6dfae5414061dd7877e4cf57c0c13cbf83fae5414092f1834ee3cf57c0386d2123fbe54140387870c1e3cf57c07e13af57fde54140
  bbox:
  - -95.248431
  - 35.7966851
  - -95.2482487
  - 35.7967986
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: nearest
    11.5m assumptive'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003640 — Nash-Swindler House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

19th-century farmhouse/saltbox with one-story wings fore/aft, porches (two screened), 18ft-square high-ceiling rooms, French/bay windows, interior+exterior chimneys. Photo: two-story white frame block, hipped roof, one-story front wing/porch.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `94b9ae30-6d7f-4dfd-8787-72b140d78cf0` v2, score 28.5, dist 11.5 m,
area 130 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
identity_held: nearest 11.5m assumptive
Anchor = footprint ring vertex-mean (-95.24833642, 35.79674630), never the NRHP point
(-95.24849550199997, 35.79686860500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×17.4 m block on footprint axes (u at 66.8°, front +v),
   hip roof, eave 6.2 m / total 8.6 m.
2. Openings/features: 4 front / 4 side bays over 2 floor band(s); porch_full,chimney2.
3. Refinement: wood wall palette [0.9, 0.87, 0.78, 1], roof [0.4, 0.36, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: nearest 11.5m assumptive") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79003640 Nash-Swindler House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 11.5m assumptive
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 19th-century farmhouse/saltbox with one-story wings fore/aft, porches (two screened), 18ft-square high-ceiling rooms, French/bay windows, interior+exterior chimneys. Photo: two-story white frame block, hipped roof, one-story front wing/porch. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extracti Model: 1. Massing: footprint-rooted 15.2×17.4 m block on footprint axes (u at 66.8°, front +v), hip roof, eave 6.2 m / total 8.6 m. 2. Openings/features: 4 front / 4 side bays over 2 floor band(s); porch_full,chimney2. 3. Refinement: wood wall palette [0.9, 0.87, 0.78, 1], roof [0.4, 0.36, 0.32, 1], water table, bands; letter Match: score 28.5, dist 11.5 m, area 130 m², name None, sources OpenStreetMap, Microsoft ML Buildings. identity_held: nearest 11.5m assumptive Anchor = footprint ring vertex-mean (-95.24833642, 35.79674630), never the NRHP point (-95.24849550199997, 35.79686860500004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 11.5m assumptive
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 19th-century farmhouse/saltbox with one-story wings fore/aft, porches (two screened), 18ft-square high-ceiling rooms, French/bay windows, interior+exterior chimneys. Photo: two-story white frame block, hipped roof, one-story front wing/porch. Evidence quality: nomination Text read for all; Photos PDF fetched Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 990->996, bbox [25.2, 9.2, 22.8]->[25.2, 9.2, 22.8] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
