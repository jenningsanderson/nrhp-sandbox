---
nrhp_ref: '86000775'
name: Pendleton County Poor Farm
state: west-virginia
county: pendleton
city: Upper Tract
address: US 220
gers_id: a6d31536-e2d3-4888-a39a-53313dfac053
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -79.2871835
lat: 38.749886133333334
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000775
anchor:
  lon: -79.2871835
  lat: 38.749886133333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000063a4cd2761d253c02f089bf00160434056f0db1063d253c0be384c8f016043400399f8fe61d253c04705a96ff45f4340935cb4b65fd253c0834b6ce3f45f43402819ef7d60d253c084882f6efe5f4340a50925dd60d253c0b911bb5bfe5f434063a4cd2761d253c02f089bf001604340
  bbox:
  - -79.2872965
  - 38.7496471
  - -79.2870919
  - 38.7500592
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000775 — Pendleton County Poor Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

County poor farm house c.1900, long seven-bay frame structure with hipped roof, American foursquare-derived multi-unit dwelling, standing-seam metal roof, concrete foundation, attached superintendent's house connected by porch. Photos distant: long white 2-story block on hill, hip roof, regular windows, smaller attached house at end.


## Match decision

Point-in-footprint score 90, 519.9 m2 very long 44.7 m trace = poor house + superintendent house + porch merged (flagged); modelled as two volumes with connecting porch.
Anchor = footprint ring vertex-mean (-79.2871835, 38.749886133333334),
never the NRHP point [-79.28724190899999, 38.74975927200006]. Footprint 519.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.0 m from nomination
description + photo proportion; Overture height 2.790339469909668 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: seven-bay front rhythm
restored (door in centre bay, three windows each side, seven upper;
rear given same seven-bay rhythm instead of invented six); main block
shortened within the merged trace (32.4->27.0 m) and superintendent
volume shortened/lowered (eave 6.0->5.2 m) with subordinate connecting
porch; chimneys verified against distant photo -- one visible on the
smaller house, so the two unevidenced main-block chimneys removed.
Merged footprint remains sub-volumes only; fit may stay <3 honestly.
`rounds/stage-5.gltf` == `candidate.gltf`; `render.png` regenerated.
Held pending re-judge; not re-judged by fixer.

## Judge reviews

# JUDGE — 86000775 Pendleton County Poor Farm

Independent judge (did not sculpt). Evidence: Section 7/photos (c.1900 long seven-bay frame poor house, hipped standing-seam roof, concrete foundation, attached superintendent's house connected by porch; distant photos of long white two-story block); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Long hipped two-story block plus smaller attached house and connecting porch present, but both volumes are near-equal height and the main block is stretched by the merged trace. |
| Openings/bays | 3.0 | Eight front windows plus a centre door against documented seven bays, door crowding the central bays; rear rhythm invented at six bays. |
| Features | 3.0 | Connecting porch columns and trim bands present; three chimneys are unevidenced in the distant photos/text summary and porch detail is token. |
| Materials/color | 3.5 | White siding, grey metal roof and pale foundation match distant photos. |
| Footprint fit | 2.5 | 519.9 m2, 44.7 m trace merges poor house, superintendent's house and porch into one footprint; point-in-footprint score 90 but outline is not one building. |

Final scores: 3.5/3.0/3.0/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged footprint stretches the seven-bay poor house and the model adds an eighth front bay.

Specific fix instructions:
- Restore seven-bay front rhythm with door in a bay, and shorten/lower the superintendent volume per photos.
- Verify or remove the three chimneys against photos; keep connecting porch subordinate.
- Regression/detail: regular sash rhythm otherwise; hip silhouette correct, no dormers/signage invented.

footprintProblem: merged

## Re-judge — stage 5 (independent, did not sculpt/fix)
Seven-bay rhythm with centre door is restored, main block shortened, superintendent volume lowered and only the photo-verified chimney remains. Sash still read as narrow slits, connecting porch remains token, and the volumes still sit inside one merged 44.7 m trace, so footprint fit stays honestly below 3.
Final scores: 3.5/3.5/3.0/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged footprint still contains both houses and the porch as a single outline.
footprintProblem: merged
