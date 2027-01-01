---
nrhp_ref: '99001403'
name: Hamilton, Martin, House
state: west-virginia
county: nicholas
city: Summersville
address: WV 39
gers_id: b0435059-ecd0-42d3-8eb0-38b65c3663f9
overture_version: 2
status: finished
held_reason: null
lon: -80.86001258
lat: 38.2873648
eave_height_m: 3.3
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001403
anchor:
  lon: -80.86001258
  lat: 38.2873648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000193a7650093754c06a7528f9c7244340d25f9e84083754c0b79ca62ac8244340c683d2bc083754c07bc03c64ca244340b9cc446c0b3754c0341477bcc924434018d57d5b0b3754c016e75e16c924434071d52b1b0c3754c087fe64e7c82443401288d7f50b3754c0bebb3a6cc7244340b92b05ee0a3754c0825bd2acc7244340837467dc0a3754c017354ef9c6244340d861f140093754c0db02f85dc7244340193a7650093754c06a7528f9c7244340
  bbox:
  - -80.8601139
  - 38.2873222
  - -80.8598949
  - 38.2874265
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 99001403 — Hamilton, Martin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

One-story farmhouse 1893, clapboard, corrugated metal intersecting gables, stone/brick piers with lattice crawl-space, south front off-centre gable and centred shed-roof porch with cut-out rail and four posts, two porch doors flanking 6/6 window, 2/2 pair on east gable, small brick chimney, rear off-centre gable and recessed porch, 1936 eight-foot east addition. Photos: long white 1-story house, front porch, cross gable left, metal roof.


## Match decision

Dist 2.3 m score 37.7, 147.9 m2 irregular footprint incl. porch/addition; accepted.
Anchor = footprint ring vertex-mean (-80.86001258, 38.2873648),
never the NRHP point [-80.86009310599997, 38.287407029000065]. Footprint 147.9 m2,
dist 2.3 m, score 37.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.3 m, total 5.6 m from nomination
description + photo proportion; Overture height 3.9935824871063232 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Judge reviews

# JUDGE — 99001403 Hamilton, Martin, House

Independent judge (did not sculpt). Evidence: Section 7/photos (1893 one-story clapboard farmhouse, corrugated-metal intersecting gables, stone/brick piers with lattice crawl space, off-centre front gable, centred shed porch with cut-out rail/four posts, two porch doors flanking 6/6 window, 2/2 pair on east gable, small brick chimney, rear gable/recessed porch, 1936 east addition); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Long one-story intersecting-gable form and front cross-gable match photos; 1936 addition and rear gable/recessed porch are not distinguished. |
| Openings/bays | 4.0 | Porch doors flanking centre window, four porch posts and east gable pair all present; side/rear windows generic. |
| Features | 3.5 | Cut-out rail approximated by balustrade, small chimney and steps present; lattice crawl space reduced to a dark band. |
| Materials/color | 4.0 | White clapboard and pale corrugated-metal roof match photos. |
| Footprint fit | 3.5 | 147.9 m2 irregular footprint including porch/addition at 2.3 m, score 37.7; foundation slab is a plain rectangle under the irregular trace. |

Final scores: 3.5/4.0/3.5/4.0/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Rear elevation: documented rear off-centre gable and recessed porch are absent, leaving a plain back wall.

Specific fix instructions:
- Add rear gable/recessed porch and articulate the east addition; model lattice piers under the skirt.
- Regression/detail: porch bay rhythm and cross-gable silhouette correct; chimney small/off-centre as documented, no invented dormers.

footprintProblem: none
