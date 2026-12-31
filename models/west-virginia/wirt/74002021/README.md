---
nrhp_ref: '74002021'
name: Beauchamp-Newman House
state: west-virginia
county: wirt
city: Elizabeth
address: Court St.
gers_id: 25f68d13-0e4f-4816-b8b2-d422882655a4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.3935787875
lat: 39.0644680625
eave_height_m: 5.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002021
anchor:
  lon: -81.3935787875
  lat: 39.0644680625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b19f6a99315954c068a55a5540884340d5754ded315954c0216f5e413f884340ed4a2602305954c075cf15003e88434041a841872f5954c0f23279b93e884340712f7ab82e5954c02c3fba2242884340594634cb2f5954c0b4acfbc742884340e185634c305954c0df03cf184188434016687748315954c01445a39641884340b19f6a99315954c068a55a5540884340
  bbox:
  - -81.3936723
  - 39.0643921
  - -81.3934766
  - 39.064538
publishable: false
footprint_problem: irregular
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74002021 — Beauchamp-Newman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, fix round after stage-4 judge, pending re-judge).

## Evidence

Brick house c.1840, common bond, stone lintels/sills/foundation, simple brick cornice; west plain gable, southern stepped gable, SE corner hipped; doors north/east lower-right, south near centre; c.1900 2-story wood section NW corner. Photo facing south: 2-story brick, 3 bays, white-trimmed sash, centre door, low gable roof.

## Match decision

Name-sim 1.00 dist 19.3 m score 45.7, 147 m2 irregular footprint incl. NW wood addition; accepted on name+address convergence over nearer unnamed candidate.
Anchor = footprint ring vertex-mean (-81.3935787875, 39.0644680625),
never the NRHP point [-81.39352686099994, 39.064220067000065]. Footprint 146.8 m2,
dist 19.3 m, score 45.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Beauchamp-Newman House. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.8 m, total 8.4 m from nomination
description + photo proportion; Overture height 4.6273884773254395 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix round (WV4a HELD)

Applied JUDGE.md fix instructions: explicit stepped southern gable with stone caps, hipped SE corner, plain west gable kept, NW c.1900 section in light siding material with dark sash, south 3-bay centre-door elevation with stone lintels/sills, brick cornice/watertable. `rounds/stage-5.gltf` = `candidate.gltf`; render `rounds/render-stage-5.png`. Status remains held pending independent re-judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 74002021 Beauchamp-Newman House

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (brick house c.1840, common bond, stone lintels/sills/foundation, simple brick cornice; west plain gable, southern stepped gable, SE corner hipped; doors north/east lower-right and south near centre; c.1900 2-story wood section NW corner), photo facing south (2-story brick, 3 bays, white-trimmed sash, centre door, low gable roof), render-74002021.png inspected; geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | 2-story gabled brick block plus lower wing present; stepped southern gable and hipped SE corner do not read, roof is one dark slab. |
| Openings/bays | 3.0 | Sash present on ends; long elevation largely blank and south 3-bay centre-door rhythm not legible in render. |
| Features | 2.5 | Chimneys token; brick cornice, stone lintels/sills and watertable foundation weak. |
| Materials/color | 3.0 | Red brick/dark roof correct for main house, but c.1900 NW wood section is rendered as brick. |
| Footprint fit | 3.0 | Name-similarity 1.00 match at 19.3 m, 146.8 m2 irregular footprint including NW wood addition; accepted on name/address convergence. |

Final scores: 3.0/3.0/2.5/3.0/3.0 = 2.90
Verdict: HELD
Largest discrepancy: The unusual roof described in Section 7 — plain west gable, stepped southern gable, hipped SE corner — is replaced by a generic gable, and the wood NW section reads as brick.

Specific fix instructions:
- Model stepped southern gable and hipped SE corner explicitly; keep west gable plain.
- Render NW c.1900 section in wood/siding material distinct from brick; populate south 3-bay elevation with centre door and white-trimmed sash, add stone lintels/sills.
- Regression/detail pass: sash rhythm regular, no irregular-window regression; no spire/statue-type silhouette error. No prior judged round.

footprintProblem: irregular 146.8 m2 footprint includes NW wood addition; match 19.3 m from NRHP point on name/address convergence

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv4 nomination Section 7/photos, rounds/render-stage-5.png. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (2-story brick block, plain west gable, stepped southern gable and hipped SE corner now explicit, stepped caps read crenellation-like); Openings/bays 3.5 (south 3-bay centre-door elevation populated with white-trimmed sash and stone lintels/sills); Features 3.0 (brick cornice/watertable present, chimneys and stepped-gable caps token/exaggerated); Materials/color 3.5 (red brick main house vs light siding NW c.1900 wood section now distinct); Footprint fit 3.0 (146.8 m2 irregular footprint including NW addition, 19.3 m name/address match). Regression: sash rhythm regular, no spire/statue silhouette error.

Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Stepped southern gable caps read as crenellation and NW wood section/roof junction remains oversized versus the brick house.
footprintProblem: irregular 146.8 m2 footprint includes NW wood addition; match 19.3 m from NRHP point on name/address convergence
