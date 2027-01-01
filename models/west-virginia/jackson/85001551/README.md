---
nrhp_ref: '85001551'
name: Rankin Octagonal Barn
state: west-virginia
county: jackson
city: Silverton
address: CR 3
gers_id: 15244132-1393-4ffd-bc2c-4700f19e274d
overture_version: 4
status: finished
held_reason: null
lon: -81.695490525
lat: 38.9459939375
eave_height_m: 4.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001551
anchor:
  lon: -81.695490525
  lat: 38.9459939375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000017b25f1c816c54c05458045a157943402301593e816c54c0472e49af17794340295fd042826c54c0b83f170d197943407b40eac0836c54c0767e9b0f19794340c87bd5ca846c54c07756c15e17794340a4ea0dad846c54c0f5c594fe147943409f5e8484836c54c09dc88278137943402903acfa816c54c097f1a5a61379434017b25f1c816c54c05458045a15794340
  bbox:
  - -81.695605
  - 38.9459067
  - -81.6953803
  - 38.9460773
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 85001551 — Rankin Octagonal Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Octagonal barn 1890s, eight-sided frame, vertical wide board siding, each side 24 ft, no foundation (sills on stone blocks), corrugated roof in two sectional tiers with clerestory gap, matching octagonal cupola with sectional conical roof, no windows in siding. Photos: low octagonal barn, two-tier conical roof, cupola, centre door on one face.


## Match decision

Point-in-footprint score 90, 292.7 m2 octagon c.18.9 m across vs 24 ft sides (c.17.7 m across flats); accepted.
Anchor = footprint ring vertex-mean (-81.695490525, 38.9459939375),
never the NRHP point [-81.69544108099996, 38.94602428700006]. Footprint 292.7 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board-and-batten), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 10.6 m from nomination
description + photo proportion; Overture height 3.606334924697876 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5

Stage 5 fix (judge 3.30 HELD, pending re-judge): roof tiers rebuilt as aligned octagonal frustums -- lower cone truncated, inset dark clerestory band, upper cone seated without intersection triangles; unevidenced eave brackets and rear door removed (sole documented door retained, siding windowless); flat finial bar replaced with small cap/finial. Rebuilt, rounds/stage-5.gltf == candidate.gltf, render.png regenerated and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Judge reviews

# JUDGE — 85001551 Rankin Octagonal Barn

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-85001551.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Octagonal drum with two-tier sectional conical roof and octagonal cupola; clerestory tier geometry pokes through lower cone as brown triangles in render. |
| Openings/bays | 3.5 | Correctly windowless siding with centre door; second rear door is unevidenced in README/photos. |
| Features | 3.0 | Cupola and door present; brackets under eaves on three faces are unevidenced complexity and finial is a flat bar. |
| Materials/color | 3.0 | Weathered board siding and grey corrugated roof plausible; clerestory band same brown as walls, tiers not distinguished. |
| Footprint fit | 3.5 | Point-in-footprint score 90, 292.7 m2 octagon c.18.9 m across vs c.17.7 m across flats from 24 ft sides; slightly oversize. |

Final scores: 3.5/3.5/3.0/3.0/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Clerestory tier intersects the lower cone, producing broken brown triangles across the roof in the render.
Specific fix instructions:
- Rebuild two roof tiers with clean clerestory gap: lower cone truncated, vertical clerestory band inset, upper cone seated without intersection triangles.
- Remove unevidenced eave brackets and verify/remove rear door against nomination photos; replace flat finial bar with small cap/finial.
- Regression/detail: octagonal rhythm regular, no windows correct; cupola silhouette correct, bracket complexity without evidence is a defect.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Verified candidate==rounds/stage-5.gltf and viewed render.png against nomination sheet. Fixes land cleanly: lower cone truncated, inset dark clerestory band, upper cone seated without intersection triangles, unevidenced eave brackets and rear door removed, sole door retained in windowless siding, and flat finial replaced by a small cap. Regression/detail: octagonal rhythm regular, cupola silhouette correct, no invented windows; door face shows some triangulation glitch and siding is flat brown rather than weathered boards. Footprint octagon (292.7 m2) remains slightly oversize vs 24 ft sides but honestly traced.
Final scores: 4.0/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Flat brown siding and a glitchy door face understate the weathered board barn in the photos.
footprintProblem: none
