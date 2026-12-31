---
nrhp_ref: 74001146
name: Caliente Railroad Depot
state: nevada
county: Lincoln
city: Caliente
address: 100 Depot Ave.
gers_id: 24592d02-53dc-428a-ba8a-ea82c5de5c1c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.51430177
lat: 37.61258213
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001146
sculpt: sculpt.py
anchor:
  lon: -114.51430177
  lat: 37.61258213
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000097b4988eefa05cc006e22b7068ce42405c717154eea05cc0bac61d2565ce424045ed235ceda05cc0c6127b0d66ce4240994a3fe1eca05cc049f7cec364ce424094ade419eaa05cc0546b065d67ce42405e978686eaa05cc0121a1c8068ce42409b17cc04e8a05cc0c32ee5d76ace42401206afa7e7a05cc0822beadd69ce424008f13790e4a05cc04b3acac16cce4240785e2a36e6a05cc02b85402e71ce424097b4988eefa05cc006e22b7068ce4240
  bbox:
  - -114.5146214
  - 37.6124501
  - -114.5139504
  - 37.612829
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001146 — Caliente Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1923 Union Pacific Mission Revival depot (now City Hall/library), stucco, red tile roofs, long arcade of round arches at ground floor, two shaped-gable (curvilinear parapet) pavilions, 2nd-floor rectangular windows, tile shed roof over arcade between pavilions, CALIENTE sign. Photo 1 (historic): ~17-arch arcade, pavilions at 1/4 and 3/4 points, hills behind. Nomination text sparse (interior oak/tile).

Heights: Eave 7.4/pavilion parapet 10.2 m: 2-story Mission depot, Photo 1 proportions.

## Match decision

REASSIGNMENT: named cand0 Caliente Railroad Depot 126 m2/16 m and cand1 76 m2 rejected by size - depot in Photo 1 is ~58 m long; cand2 Caliente City Hall 941 m2, 58.5 m long uv, score 18.5, 34.9 m, is the same building in current civic use. u=30deg NE along length, arcade front NW (+v). Flagged assumptive/reassigned, anchor unverified.
Chosen candidate index 2: score 18.5, dist 34.9 m, area 941.3 m2,
name 'Caliente City Hall', evidence ["name-sim 0.54 'Caliente City Hall'"]. Anchor = footprint ring vertex-mean
(-114.51430177, 37.61258213), never the NRHP point [-114.51499459699994, 37.61245758900003].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 2.90, largest: flattened shaped-gable pavilions, arcade as teeth, no sign): pavilion parapets raised in stepped shaped-gable tiers with tile caps at 1/4 and 3/4 points, full 17-arch arcade on front wall under tile shed roof, second-floor and pavilion window rhythm, CALIENTE sign band. City Hall footprint identity/anchor still flagged reassigned. Regression: even 17-arch rhythm retained. Awaiting independent re-judge.

## Judge reviews

# Judge — 74001146 Caliente Railroad Depot

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 3/2.5/2.5/3.5/3
Final scores: 3/2.5/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Shaped-gable pavilions flattened behind main roof and ~17-arch arcade reads as small triangular teeth; CALIENTE sign absent
footprintProblem: unsure-match

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Raise/curve pavilion parapets at 1/4+3/4 points, full round-arch arcade with tile shed roof, 2nd-floor window rhythm, CALIENTE sign; confirm City Hall footprint identity/anchor.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 3.5/3/3/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: City Hall footprint identity/anchor reassigned; pavilion parapets still low/stepped not curvilinear and pavilion overlays occlude parts of 17-arch arcade
footprintProblem: unsure-match
Regression vs stage-3: round-arch arcade, raised pavilions, 2nd-floor rhythm and CALIENTE sign band improved; even arch rhythm in code, occlusion gaps remain.
