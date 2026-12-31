---
nrhp_ref: '86003232'
name: Kanawha Hotel
state: west-virginia
county: wirt
city: Elizabeth
address: 111 Court St.
gers_id: 8b4b1ba7-916b-4c69-84d2-0c7f99bd3286
overture_version: 2
status: finished
held_reason: null
lon: -81.3931835875
lat: 39.064319437500004
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003232
anchor:
  lon: -81.3931835875
  lat: 39.064319437500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000489ffb172d5954c0a054fb743c884340cd8987412a5954c01e7c17a53a8843401a55e12a2a5954c0d611d1f93a8843404a80f513295954c000ab23473a884340fd416ed0285954c0296c50453b8843409ef7b5e4275954c083b751ae3a884340aabc789a275954c01deca8c53b8843401f51fc732c5954c0b09f0fe03e884340489ffb172d5954c0a054fb743c884340
  bbox:
  - -81.3933773
  - 39.0642785
  - -81.3930422
  - 39.0644188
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

# 86003232 — Kanawha Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, pending re-judge; stage 4 was the judge gate).

## Evidence

Log-core clapboard hotel: main pen 46'8x26 ft multi-story, 1870 frame additions 13x24 ft (2-story) and 24x12'6 1-story, 2-story front porch and 1-story side porch c.1870, standing-seam metal main roof, attic bedrooms. Photos: white clapboard, steep gable main block, full-width 2-story front porch with turned posts, lower rear additions, well pavilion SE (not modelled).

## Match decision

Point-in-footprint + name-sim 0.79 score 109.7, 211 m2 footprint incl. additions; accepted.
Anchor = footprint ring vertex-mean (-81.3931835875, 39.064319437500004),
never the NRHP point [-81.39319236099999, 39.06434735300007]. Footprint 210.9 m2,
dist 0.0 m, score 109.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Little Kanawha Hotel. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.0 m, total 9.2 m from nomination
description + photo proportion; Overture height 6.063747882843018 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix

Stage 5 (judge fix, HELD 3.20): pen shrunk to documented 14.2x7.9 m; 2-story porch rebuilt across the west gable front (7.9 m) with 1-story side-porch return, additions tucked behind/offset instead of a linear chain on the long facade; attic gable windows added, undocumented chimneys removed, contributing well pavilion (4 columns, pyramidal roof) modelled detached SE, foundation band added. `rounds/stage-5.gltf` = `candidate.gltf`, render `rounds/stage-5.png`; pending independent re-judge, status remains held.

## Judge reviews

# JUDGE — 86003232 Kanawha Hotel

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (log pen 46'8x26 ft, 1870 frame additions 13x24 ft 2-story and 24x12'6 1-story, 2-story front porch + 1-story side porch c.1870, standing-seam metal main roof, well pavilion SE) and Photos (front west elevation, side south/north elevations); candidate render and sculpt.py inspected, geometry not edited. Triangulation shards in the flat render are a renderer artifact, not scored.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Steep gable main block and two stepped lower additions read, but volumes are strung linearly to c.27 m and the 2-story porch runs the full 16.2 m long facade; photos show the front porch across the west gable front with the long elevation receding, and additions tucked behind/beside, not a linear chain. Main block 16.2x8.9 m also exceeds documented 14.2x7.9 m pen. |
| Openings/bays | 3.0 | Regular 4-window + centre-door front rhythm both floors and addition windows plausible; attic gable window visible in front photo is missing, side-porch/screened openings in side photos not represented. |
| Features | 3.0 | Two-tier porch columns, upper rail and steps present; turned posts/balustrade simplified, 1-story side porch and contributing well pavilion omitted, two ridge chimneys undocumented in Section 7/photos. |
| Materials/color | 3.5 | White clapboard siding and grey standing-seam-look roof match photos; no seam relief, additions same palette (correct) but no foundation distinction. |
| Footprint fit | 3.5 | Point-in-footprint, name-sim 0.79, 210.9 m2 incl. additions; modelled plan area converges, but rectangular linear arrangement approximates the trace rather than tracing porch/addition notches. |

Final scores: 3.0/3.0/3.0/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Porch/addition arrangement — full-length porch on the long facade and linear addition chain contradict the photo front (porch across gable front, additions behind/beside), so the hotel does not read from its documented front elevation.

Specific fix instructions:
- Re-orient/rebuild porch across the west gable front (26 ft width) with 1-story side porch return per side photos; move 1870 additions behind/beside main pen per footprint/photos, shrink main pen toward 14.2x7.9 m.
- Add attic gable window, remove or evidence the two chimneys, add well pavilion or record omission explicitly in README.
- Regression/detail pass: window regularity fine, no irregular-window regression; silhouette gable correct, no spire/statue-type error. No prior judged round.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv1/cache-wv4 nomination Section 7/photos, stage-5 render. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (pen shrunk 14.2x7.9 m, porch across gable front, additions tucked/offset); Openings/bays 3.5 (attic gable windows added, regular front rhythm, side-porch return); Features 3.5 (two-tier porch, well pavilion detached SE, undocumented chimneys removed, foundation band); Materials/color 3.5 (white clapboard/grey roof match photos, no seam relief); Footprint fit 3.5 (point-in-footprint incl. additions, rectangular approx. of notches). Regression: no chimneys, porch silhouette matches front photo.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Side-porch return reads as a blank triangular wall and turned posts/balustrade are simplified; additions remain a stepped chain, though porch is now across the west gable front per photos.
footprintProblem: none
