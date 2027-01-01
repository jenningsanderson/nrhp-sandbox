---
nrhp_ref: '78002275'
name: Skelly, William G., House
state: oklahoma
county: tulsa
city: Tulsa
address: 2101 S. Madison
gers_id: 20746c8c-95e5-4a40-a36c-8ee2c0f48b06
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 8.3m score 31.7 area 444 - assumptive
  identity_held (below 34, address/road + house scale converge). Awaiting independent
  judge.'
lon: -95.98007749
lat: 36.13304954
eave_height_m: 11
total_height_m: 14
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002275
sculpt: sculpt.py
anchor:
  lon: -95.98007749
  lat: 36.13304954
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000005b7226b7b7fe57c0ce4f166305114240735b6ca4b6fe57c07f08bb720711424078431a15b8fe57c096ce8767091142408ac8b08ab7fe57c0e30973710a11424096873bcdb8fe57c0f46e2c280c1142406cd7df6db9fe57c095c84ff40a114240595249f8b9fe57c0d06a37b00b114240d581621abcfe57c014f6a3970711424088febfa0bbfe57c08b8862f206114240bd569d30bcfe57c0445266de05114240892f6efebafe57c051627c3d0411424059f38876bafe57c021205f4205114240bf767aefb9fe57c063fb7f8b041142403c6de8c1b8fe57c08b5a50ce061142405b7226b7b7fe57c0ce4f166305114240
  bbox:
  - -95.9802362
  - 36.1329419
  - -95.9798976
  - 36.1331835
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 8.3m score 31.7 area 444 -
    assumptive identity_held (below 34, address/road + house scale converge). Awaiting
    independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002275 — Skelly, William G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Skelly House, three-story neo-classic brick over full basement, classic two-story portico with white cut-stone columns + lotus capitals, arched windows flanking, low hip roof, rear screened sleeping porch + exterior stair (photo rear), dormers.

## Match decision

Chosen GERS `20746c8c-95e5-4a40-a36c-8ee2c0f48b06` v2, score 31.7, dist 8.3 m,
area 444.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 8.3m score 31.7 area 444 - assumptive identity_held (below 34, address/road + house scale converge).
Anchor = footprint ring vertex-mean (-95.98007749, 36.13304954), never the NRHP point [-95.98024121699996, 36.13314984400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-14.11,14.15] v[-13.04,10.14] m on footprint axes
   (u at 49.7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11 m / total 14 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: nearest 8.3m score 31.7 area 444 - assumptive identity_held (below 34, address/road + house scale converge).") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002275 Skelly, William G., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 8.3m score 31.7 area 444 - assumptive identity_held (below 34, address/road + house scale converge).
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Skelly House, three-story neo-classic brick over full basement, classic two-story portico with white cut-stone columns + lotus capitals, arched windows flanking, low hip roof, rear screened sleeping porch + exterior stair (photo rear), dormers. Model: 1. Massing: footprint-rooted rect u[-14.11,14.15] v[-13.04,10.14] m on footprint axes (u at 49.7°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 31.7, dist 8.3 m, area 444.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 8.3m score 31.7 area 444 - assumptive identity_held (below 34, address/road + house scale converge). Anchor = footprint ring vertex-mean (-95.98007749, 36.13304954), never the NRHP point [-95.98024121 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 8.3m score 31.7 area 444 - assumptive identity_held (below 34, address/road + house scale converge).
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Skelly House, three-story neo-classic brick over full basement, classic two-story portico with white cut-stone columns + lotus capitals, arched windows flanking, low hip roof, rear screened sleeping porch + exterior stair (photo rear), Stage-5 fix components: porch_gable, arches, dormer (evidence-supported: porch_gable, arches, dormer; unsupported/generic: none); triangles 982->1078, bbox [31.6, 14.2, 32.0]->[32.0, 14.2, 32.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
