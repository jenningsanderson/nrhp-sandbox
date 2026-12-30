---
nrhp_ref: 83001111
name: I.O.O.F. Building, Mason Valley
state: nevada
county: Lyon
city: Yerington
address: 1 S. Main St.
gers_id: 6a05f1dc-e02b-4351-bc69-e1cb32db5eee
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.17042992500001
lat: 38.984449425
eave_height_m: 10.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001111
sculpt: sculpt.py
anchor:
  lon: -119.17042992500001
  lat: 38.984449425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c4904193e9ca5dc0f1a6b62ffb7d434025a24e2fe7ca5dc0cd2cf823fb7d43406030c912e7ca5dc0c0a959b1097e434035bf5076e9ca5dc04e6441bc097e4340c4904193e9ca5dc0f1a6b62ffb7d4340
  bbox:
  - -119.1705063
  - 38.9842267
  - -119.1703536
  - 38.9846721
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001111 — I.O.O.F. Building, Mason Valley

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1913-14 DeLongchamps IOOF, 60x120 ft, poured concrete, east front + north facade brick American bond, flat asphalt roof, string courses, minimal parapet, former sheet-metal cornice E/N, original east storefronts, 2nd-floor 1/1 sliding sash with arched brick lintels, north multi-pane windows, 3rd floor banquet/kitchen. Photo 1: 3-story brick front, 5 arched 2nd-floor windows, dark storefront level, side wall receding.

Heights: Eave 10.6/parapet 11.4 m: 3-story lodge/commercial block, Photo 1 proportions.

## Match decision

ASSUMPTIVE: no candidate >=34 or <=25 m (best 8.4/31.6 m). East strip cand1 623 m2 (13.2x49.2 m) chosen over west strip cand0 481 m2: it fronts Main St (east facade) and area is closest to 60x120 ft=669 m2; strips are merged commercial row, so model occupies north 18.3 m of strip (north facade/Van Ness corner) at footprint depth 13 m vs nomination 36.6 m depth - truncated, flagged. u=90deg north along front, front east (-v).
Chosen candidate index 1: score 6.5, dist 33.5 m, area 623.1 m2,
name None, evidence []. Anchor = footprint ring vertex-mean
(-119.17042992500001, 38.984449425), never the NRHP point [-119.17063301699994, 38.98394261300007].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 2.30, largest: truncated merged-row strip, squat cube vs 60x120 ft): full 18.3x36.6 m nomination plan, east front kept on matched strip and depth extended west across merged row (anchor still unverified), 5 arched 2nd-floor windows, regular storefront bays, north multi-pane bays both floors, redder American-bond brick, string courses and E/N cornice. Regression: even 5-bay rhythm, no irregular openings. Awaiting independent re-judge.

## Judge reviews

# Judge — 83001111 I.O.O.F. Building, Mason Valley

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 2.5/2/2.5/2.5/2
Final scores: 2.5/2/2.5/2.5/2 = 2.30
Verdict: HELD
Largest discrepancy: Truncated merged-row strip gives squat cube, not 60x120 ft block; east front shows ~2-3 arched windows vs 5 and mangled storefront
footprintProblem: wrong-shape

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Rematch/split merged row to full 18.3x36.6 m plan; 5 arched 2nd-floor windows, original storefronts, north multi-pane bays, brick American-bond colour, string courses/cornice.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 4/4/3/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Full 18.3x36.6 m plan extended west across merged row with anchor still unverified; south/west elevations blank, canopy/sign absent
footprintProblem: wrong-shape
Regression vs stage-3: squat truncated cube fixed, 5 arched front windows + storefronts and north multi-pane rhythm now legible, brick/string courses improved; no irregular openings added.
