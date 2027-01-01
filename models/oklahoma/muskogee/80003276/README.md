---
nrhp_ref: '80003276'
name: Dragoon Commandant's Quarters
state: oklahoma
county: muskogee
city: Fort Gibson
address: 409 Creek St.
gers_id: 80532e38-8149-48c0-8c32-6b5a7a20e514
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: chose 160m2 matching
  34x48ft over 219m2 neighbour, both ~8m'
lon: -95.25770565
lat: 35.79811565
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003276
sculpt: sculpt.py
anchor:
  lon: -95.25770565
  lat: 35.79811565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d1f12c9c7fd057c08bb102322ae64140545d1b857fd057c0bc13fdeb26e64140796d80e37cd057c0757ba41c27e64140f60192fa7cd057c04419aa622ae64140d1f12c9c7fd057c08bb102322ae64140
  bbox:
  - -95.2577887
  - 35.7980628
  - -95.2576226
  - 35.7981685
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
    noted, iteration continues; awaiting independent judge; identity_held: chose 160m2
    matching 34x48ft over 219m2 neighbour, both ~8m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003276 — Dragoon Commandant's Quarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

Mid-1830s 34x48ft rectangle, simple hip roof over open full-width front porch 8x48ft, central hall flanked 18x18ft rooms, back porch, massive rough-cut stone chimneys either side of roof crown.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `80532e38-8149-48c0-8c32-6b5a7a20e514` v4, score 32.1, dist 7.9 m,
area 160 m², name None, sources Microsoft ML Buildings.
identity_held: chose 160m2 matching 34x48ft over 219m2 neighbour, both ~8m
Anchor = footprint ring vertex-mean (-95.25770565, 35.79811565), never the NRHP point
(-95.25753581799995, 35.79806036400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.1×14.5 m block on footprint axes (u at 92.5°, front +v),
   hip roof, eave 3.4 m / total 5.6 m.
2. Openings/features: 3 front / 4 side bays over 1 floor band(s); porch_full,chimney2.
3. Refinement: wood wall palette [0.88, 0.84, 0.74, 1], roof [0.42, 0.38, 0.34, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: chose 160m2 matching 34x48ft over 219m2 neighbour, both ~8m") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003276 Dragoon Commandant's Quarters
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: chose 160m2 matching 34x48ft over 219m2 neighbour, both ~8m
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mid-1830s 34x48ft rectangle, simple hip roof over open full-width front porch 8x48ft, central hall flanked 18x18ft rooms, back porch, massive rough-cut stone chimneys either side of roof crown. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those models are Model: 1. Massing: footprint-rooted 11.1×14.5 m block on footprint axes (u at 92.5°, front +v), hip roof, eave 3.4 m / total 5.6 m. 2. Openings/features: 3 front / 4 side bays over 1 floor band(s); porch_full,chimney2. 3. Refinement: wood wall palette [0.88, 0.84, 0.74, 1], roof [0.42, 0.38, 0.34, 1], water table, bands; lett Match: score 32.1, dist 7.9 m, area 160 m², name None, sources Microsoft ML Buildings. identity_held: chose 160m2 matching 34x48ft over 219m2 neighbour, both ~8m Anchor = footprint ring vertex-mean (-95.25770565, 35.79811565), never the NRHP point (-95.25753581799995, 35.79806036400004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: chose 160m2 matching 34x48ft over 219m2 neighbour, both ~8m
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Mid-1830s 34x48ft rectangle, simple hip roof over open full-width front porch 8x48ft, central hall flanked 18x18ft rooms, back porch, massive rough-cut stone chimneys either side of roof crown. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 718->724, bbox [18.1, 6.2, 12.7]->[18.1, 6.2, 12.7] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
