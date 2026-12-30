---
nrhp_ref: 90000138
name: US Post Office--Yerington Main
state: nevada
county: Lyon
city: Yerington
address: 28 N. Main St.
gers_id: 8067c2a4-eeee-4305-b267-fdaffe74b56e
overture_version: 4
status: finished
held_reason: null
lon: -119.16273675
lat: 38.988270400000005
eave_height_m: 5.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000138
sculpt: sculpt.py
anchor:
  lon: -119.16273675
  lat: 38.988270400000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000640c079d6bca5dc013d0e91e7e7e4340bea5f7e868ca5dc0720635327e7e43405981c6f168ca5dc0c4ca0d2b817e4340ffe7d5a56bca5dc06594c217817e4340640c079d6bca5dc013d0e91e7e7e4340
  bbox:
  - -119.1628203
  - 38.9882239
  - -119.1626532
  - 38.9883169
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000138 — US Post Office--Yerington Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1939-41 Colonial Revival post office, 1-story red brick on raised basement, 5-bay symmetrical west facade, centred round-arched entry with fluted pilasters/entablature/eagle, 12/12 double-hung windows flat arches, sandstone water table/sills/lintels, wood frieze/dentil cornice UNITED STATES POST OFFICE, ribbed copper hip roof front + flat rear, granite steps + iron balustrades/lamps. Photo 1.

Heights: Eave 5.4/ridge 7.6 m: 1-story raised-basement PO, Photo 1 proportions.

## Match decision

REASSIGNMENT: top cand0 Rex Drugs 1655 m2 rejected by name/size (neighbouring drugstore block); cand1 144 m2 (14.5x10.3 m, score 16, 24 m) chosen by size/address convergence for 5-bay PO. Facade west (-u), width modelled 13 m N-S slightly wider than footprint 10.3 - flagged assumptive, anchor unverified.
Chosen candidate index 1: score 16.0, dist 24.0 m, area 144.0 m2,
name None, evidence ['dist 24.0m']. Anchor = footprint ring vertex-mean
(-119.16273675, 38.988270400000005), never the NRHP point [-119.16279133999996, 38.98800780500005].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 2.80, largest: beige vs red brick, full pyramid vs copper hip + flat rear, facade wider than footprint): red-brick walls with sandstone trim, copper hip front + flat tar rear, plan resized to footprint 14.5x10.3 m, symmetric 5-bay facade, round-arch entry with pilasters/entablature/eagle disc/frieze lettering band. Reassigned-footprint identity still flagged assumptive. Regression: regular 5-bay rhythm retained. Awaiting independent re-judge.

## Judge reviews

# Judge — 90000138 US Post Office--Yerington Main

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 3.5/3/3/2/2.5
Final scores: 3.5/3/3/2/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Beige walls vs red brick; full pyramidal roof vs copper hip front + flat rear; reassigned footprint narrower than modelled 13 m facade
footprintProblem: unsure-match

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Red-brick walls with sandstone trim, hip-front/flat-rear roof, full symmetric 5-bay facade with round-arch entry/eagle/frieze lettering; verify reassigned footprint identity/width.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 4/4/3.5/4/3 = 3.70
Verdict: PASS
Largest discrepancy: Reassigned footprint identity still assumptive; eagle/lettering ticks crude and copper hip reads pyramidal at front
footprintProblem: unsure-match
Regression vs stage-3: red brick, copper-hip-front/flat-rear roof, footprint-sized plan and symmetric 5-bay round-arch facade all improved; regular rhythm retained, no X panels.
