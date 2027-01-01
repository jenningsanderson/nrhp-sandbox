---
nrhp_ref: '98000286'
name: Otterbein Church
state: west-virginia
county: jackson
city: Evans
address: Co Rd. 87/11, near jct. with WV 5
gers_id: 1e372535-9642-4314-8c38-0001326dd3bc
overture_version: 4
status: finished
held_reason: null
lon: -81.7933067
lat: 38.8317668
eave_height_m: 4.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000286
anchor:
  lon: -81.7933067
  lat: 38.8317668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cbe5f516c57254c0cdd36f157a6a434082e8a452c77254c0edf88ac9766a43408333f8fbc57254c03b12d495746a4340cb3049c0c37254c01cedb8e1776a4340cbe5f516c57254c0cdd36f157a6a4340
  bbox:
  - -81.7934157
  - 38.8316829
  - -81.7931977
  - 38.8318507
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000286 — Otterbein Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Gothic Vernacular church 1896, one-story clapboard with vertical wainscoting, two front doors flanking centre three-angle bay, pointed transoms over 2/2 sash, shingled bay gable with dentil trim, circular plaque above bay, square tower with vents, brackets and hipped-pyramidal roof with finial, gabled asphalt roof, stone piers, three windows each long side, rear blank. Photos: white church, front bay and tower, Gothic side windows.


## Match decision

Dist 3.3 m score 36.7, 166.6 m2 rectangle incl. front bay/tower zone; accepted.
Anchor = footprint ring vertex-mean (-81.7933067, 38.8317668),
never the NRHP point [-81.79329268199996, 38.83167678600006]. Footprint 166.6 m2,
dist 3.3 m, score 36.7, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 9.2 m from nomination
description + photo proportion; Overture height 2.8931567668914795 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Judge reviews

# JUDGE — 98000286 Otterbein Church

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-98000286.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | One-storey gabled nave, three-angle front bay and square tower with pyramidal cap/finial match photos; tower slightly rectangular in plan. |
| Openings/bays | 4.0 | Three Gothic windows per long side, twin front doors flanking bay, bay Gothic windows and circular plaque present; pointed transoms/2/2 sash not divided. |
| Features | 3.5 | Finial, brackets, plaque disc and steps present; tower vents, shingled bay gable/dentils and vertical wainscoting token. |
| Materials/color | 4.0 | White clapboard and dark asphalt roof correct; stone piers/foundation band pale. |
| Footprint fit | 3.5 | 166.6 m2 rectangle incl. bay/tower zone, dist 3.3 m score 36.7; plan converges, front projection approximated. |

Final scores: 4.0/4.0/3.5/4.0/3.5 = 3.80
Verdict: PASS
Largest discrepancy: Tower vents and bay-gable shingling/dentils are token, though nave, bay, doors and Gothic rhythm read clearly.
Specific fix instructions:
- Optional polish: louvered tower vents, shingled bay gable with dentil trim, sash divisions; no geometry change required for pass.
- Regression/detail: bay rhythm regular, finial silhouette correct (not spire/statue), no unevidenced dormers/chimneys.

footprintProblem: none
