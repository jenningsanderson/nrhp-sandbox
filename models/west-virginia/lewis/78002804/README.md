---
nrhp_ref: '78002804'
name: Bennett, Jonathan M., House
state: west-virginia
county: lewis
city: Weston
address: Court Ave.
gers_id: 83cc0fc0-b74e-49a2-a78e-b3208739d14d
overture_version: 2
status: finished
held_reason: null
lon: -80.46521454285714
lat: 39.036468428571425
eave_height_m: 8.0
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002804
anchor:
  lon: -80.46521454285714
  lat: 39.036468428571425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000004f6e2585c31d54c0d745764aac844340ee597cafc61d54c082f3f3f0af844340c9a8d7d2c81d54c055af1177ab8443409a160676c61d54c033cbf9bda8844340d6bb896bc61d54c0e5ff9fd4a8844340ad5681b5c51d54c0d8c17751aa8443403cfdfbe7c41d54c0e5b7e864a98443404f6e2585c31d54c0d745764aac844340
  bbox:
  - -80.4653823
  - 39.0363996
  - -80.4650586
  - 39.0366193
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 78002804 — Bennett, Jonathan M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

High Victorian Italianate brick mansion 1874-75, seventeen rooms, mansarded 4.5-story entrance tower between north-south main block and east-west ell, high-pitched gabled ell, gabled dormers, tall corbel-capped chimney, heavy brackets, balustraded tower balcony, elaborate bargeboard lattice with pendant at front gable, pressed-tin window hoods, segmental/round window heads, veranda. Photos: red brick, tall mansard tower with dormers/balcony, steep front gable with bargeboard, bay windows, columned porch.


## Match decision

Point-in-footprint score 90, name Louis Bennett Public Library (reuse), 356.1 m2 L footprint; accepted.
Anchor = footprint ring vertex-mean (-80.46521454285714, 39.036468428571425),
never the NRHP point [-80.46520730799995, 39.03654948500008]. Footprint 356.1 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Louis Bennett Public Library. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.0 m, total 16.2 m from nomination
description + photo proportion; Overture height 5.888124942779541 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5

Stage 5 fix (judge 3.10 HELD, pending re-judge): mansarded 4.5-storey tower moved out of the main block into the L-notch as a distinct projecting volume between main block and ell, rising clear above both roofs with mansard dormers; balustraded tower balcony, bargeboard lattice with pendant at front gable (main roof re-axed so gable faces front), bay windows, pressed-tin window hoods, veranda enlarged to photo scale. Rebuilt, rounds/stage-5.gltf == candidate.gltf, render.png regenerated and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Stage 6

Stage 6 fix (re-judge 3.40 HELD, pending re-judge): 4.5-storey mansarded tower re-scaled to dominate the roofscape per nomination photos -- wider projecting volume in the L-notch, walls to 13.6 m, steep mansard + cap apex 17.4 m, rising clear above the main ridge (lowered to 11.2 m) and ell ridge (10.2 m); balustraded balcony raised to below the mansard (front + west return), larger mansard dormers on three faces, tower windows on four levels, bargeboard lattice/pendant enlarged at the front gable. Rebuilt, rounds/stage-6.gltf == candidate.gltf, render.png regenerated from the front viewpoint and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Judge reviews

# JUDGE — 78002804 Bennett House / Louis Bennett Library

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-78002804.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 2.5 | Main block and ell present but 4.5-storey mansarded entrance tower is buried inside main-block volume, barely emerging above roof in render; identity massing lost. |
| Openings/bays | 3.0 | Arched windows regular on main/ell/tower face; bay windows, pressed-tin hoods and segmental/round head variety absent, tower windows stacked on one face only. |
| Features | 3.0 | Dormers, brackets, balcony rail, small veranda with 3 columns and chimneys present; elaborate bargeboard lattice/pendant, balustraded balcony and veranda scale token/absent. |
| Materials/color | 3.5 | Red brick and dark roof correct; trim/hood contrast weak. |
| Footprint fit | 3.5 | Point-in-footprint score 90, name Louis Bennett Public Library, 356.1 m2 L footprint; plan converges, tower position within it misused. |

Final scores: 2.5/3.0/3.0/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: The mansarded 4.5-storey tower, the building's identity, is swallowed by the main block instead of standing between block and ell.
Specific fix instructions:
- Reposition tower as distinct projecting volume between north-south block and east-west ell, rising clear above both roofs with mansard cap and dormers.
- Add balustraded tower balcony, bargeboard lattice with pendant at front gable, bay windows and pressed-tin hoods; enlarge veranda to photo scale.
- Regression/detail: window rhythm regular; dormers/chimneys documented, but tower silhouette currently a defect, no statue/spire issue.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Verified candidate==rounds/stage-5.gltf and viewed render.png against nomination sheet. Fixes land in part: tower is now a distinct projecting volume in the L-notch with mansard dormer, triple bay windows and pressed-tin hood tokens present, veranda and balcony elements added. Regression/detail: window rhythm regular and dormers/chimneys documented, but tower still does not rise clear above both roofs as the 4.5-storey identity element in the photos, mansard cap is small, and bargeboard lattice/pendant plus balustraded balcony are token at the render edge. Footprint L trace (356.1 m2, name-convergent) remains fair; tower placement within it is improved but under-scaled.
Final scores: 3.0/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: The mansarded tower is distinct but under-scaled, failing to dominate the roofscape as in the nomination photos.
footprintProblem: none

## Re-judge — stage 6 (independent, did not sculpt/fix)
Verified candidate.gltf identical to rounds/stage-6.gltf (md5 match) and viewed render.png against the cache-wv6 nomination photos and README stage-6 note. The re-scaled 4.5-storey mansarded tower (walls to 13.6 m, apex 17.4 m) now rises clear above the lowered main ridge (11.2 m) and ell ridge (10.2 m) as the dominant roofscape element, with larger mansard dormers on three faces, tower windows on four levels, and the balustraded balcony raised below the mansard on front and west return; the enlarged bargeboard lattice/pendant reads at the front gable. Regression check: regular arched/segmental window rhythm, triple bay windows, pressed-tin hoods, veranda and chimneys remain documented with no invented dormer/chimney count, though the main roof plane is still a large featureless expanse and the mansard cap geometry is cluttered where it meets the ell roof, capping massing at 3.5. The 356.1 m2 L footprint is name-convergent (Louis Bennett Public Library, point-in-footprint) and the tower now sits correctly in its notch.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: The main roof is still one large plain plane and the mansard cap is cluttered at the ell junction, so the tower dominates by height more than by crisp silhouette.
footprintProblem: none
