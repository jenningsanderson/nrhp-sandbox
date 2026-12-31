---
nrhp_ref: 80000316
name: Sawyer Building
state: new-hampshire
county: strafford
city: Dover
address: 4--6 Portland St.
gers_id: b51e6b81-32d9-4bf6-93d2-c7faeac15be0
overture_version: 2
status: finished
lon: -70.8718896
lat: 43.1963253
eave_height_m: 9.6
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000316
sculpt: sculpt.py
anchor:
  lon: -70.8718896
  lat: 43.1963253
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000736ac251cdb751c0f4041d08249945400de19865cfb751c04ee08c50229945407f880d16ceb751c0790f86f01e994540bb8c518dcdb751c0afb2b6291e994540eb419ce2ccb751c0bbbc94151e994540e59b6d6eccb751c002df23511e994540c286a757cab751c04260e5d02299454056ca7c51ccb751c02fa704c424994540f6909504cdb751c0be67244223994540736ac251cdb751c0f4041d0824994540
  bbox:
  - -70.8720335
  - 43.1962306
  - -70.871725
  - 43.1964345
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000316 — Sawyer Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, re-judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1825 three-story round-cornered brick Federal commercial block, irregular triangular 52x62x38 ft on triangular lot (Main St east, Portland St west), cut granite foundation, SE+SW elevations 17 bays incl. 5 entries with granite surrounds, granite lintels, 12/8 and 6/6 sash, low third-story hipped roof, 4 high narrow chimneys near end walls. Photo viewed: curved corner, brick, granite lintels, tall chimney, low hip roof.

## Match decision

REJECTED tranche top b8f66163 'In Motion Chiropractic' (43 Main St = Reade House, rectangular, wrong identity) and other rectangular candidates. Reassigned in same Overture release to b51e6b81: triangular/round-corner footprint 21.9x19.7 m bbox, height 9.69 m, at published Sawyer coordinates 43.19639,-70.87194 between Main/Portland. identity_held: reassignment beyond tranche candidates, shape+coordinate verified.
Anchor = footprint ring vertex-mean (-70.8718896, 43.1963253), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 55.9°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

5. Fix round (judge HELD 3.20): rectangular hip roof replaced with hip clipped to triangular footprint polygon (inset top polygon, no overhang beyond prism); south corner rounded as arc facets; fourth chimney added near curved corner (4 total); SE+SW restored to 17 regular bays incl. 5 entries (SE 11 bays/3 doors, SW 6 bays/2 doors); granite lintels over SE windows.

Heights eave 9.6 m / total 13.0 m (roof 11.3, tallest chimney 13.0).

6. Fix round (re-judge HELD 3.40): clipped-hip top lowered from 13.0 m (TOTAL, which swallowed chimneys) to ROOF_TOP 11.3 m low third-storey silhouette; four chimneys re-rooted at 9.4 m with tops 12.6-13.0 m standing 1.3-1.7 m proud of ridge; granite entry surrounds (jambs+lintel) on 3 SE doors, granite lintels over 2 SW entries. Bay rhythm unchanged.

## Judge reviews

# Judge review — 80000316 Sawyer Building
Judge agent: separate judge
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Rectangular hip roof overhangs triangular prism and round corner is angular; clip roof to footprint, round corner, add fourth chimney.
footprintProblem: complex
Triangular brick massing, granite foundation/lintels and low hip roof capture flatiron identity.
Bay rhythm is regular but counts are approximate vs 17 bays/5 entries on SE+SW elevations.
Photo shows curved corner and tall narrow chimneys; model has angular corner and only three chimneys.
Shape/coordinate reassignment is convincing, yet roof/footprint geometry mismatch is a clear regression.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Clipped hip now rises to TOTAL 13.0 m, swallowing the chimneys; lower the hip top to about 11.3 m so it reads as the documented low third-storey roof and chimneys stand clear.
footprintProblem: complex
Triangular clipped roof, rounded south corner, 17 regular SE+SW bays with 5 entries, granite lintels/foundation and four chimneys fix the stage-3 rectangular-overhang and bay-count defects.
Roof height is a silhouette regression vs stage 3/README (11.3 m), and granite entry surrounds are still absent.
Improvement vs prior 3.20, but massing/features remain below the pass bar.

## Re-judge after stage 6
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Hip top is a broad flat scaled-polygon plateau at 11.3 m rather than a low ridge, and SW entries have granite lintels only, no jambs; shrink top polygon toward a ridge line and complete SW surrounds.
footprintProblem: complex
Lowered clipped hip (11.3 m) with four chimneys standing 1.3-1.7 m proud and granite SE entry surrounds fix both stage-5 defects; render confirms chimney silhouette clear of roof.
17 regular SE+SW bays incl. 5 entries, rounded corner, granite lintels/foundation unchanged — no window-regularity or complexity regression vs stage 3/5.
Prism area 313 m2 matches reassigned footprint 315 m2, but hand polygon/notch still approximates the complex footprint, so footprint fit stays 3.
Improvement vs prior 3.40; all categories now at/above bar.
