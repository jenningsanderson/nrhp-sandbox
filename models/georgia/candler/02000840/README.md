---
nrhp_ref: 02000840
name: Metter High School
state: georgia
county: candler
city: Metter
address: Jct. of College St. and Vertia St.
gers_id: c66e792d-34be-438e-8dce-198b3f09daf9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.06399558
lat: 32.39549385
eave_height_m: 8.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000840.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000840.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000840
sculpt: sculpt.py
anchor:
  lon: -82.06399558
  lat: 32.39549385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008da328861a8454c05dd7d41e9b3240404e36d4de168454c081c75cbe9a3240404ef1b8a8168454c01f1d0d96a032404047d22467178454c07e5358a9a0324040a1d56e60178454c0e374ed66a1324040bdce3c6f198454c0ad19749da13240403a4c4574198454c06ca0af0fa132404064df5f4e1a8454c01fd55526a13240408da328861a8454c05dd7d41e9b324040
  bbox:
  - -82.0641189
  - 32.3953474
  - -82.063883
  - 32.3955571
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000840 — Metter High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 2/3/2/3/4 = 2.80 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence

1921 two-story brick Neoclassical school, full-height pedimented portico on four Doric columns + two brick pilasters with wide entablature on north front, double entry with transom/sidelights, large full-height brick panels flanking entrance, west/east facades two groupings of five 8/8 sash per floor, rear entry + three 8/8 above. Photos 1-2 viewed (front portico, west side). Roof form not stated; low hip inferred from photo massing.

## Match decision

Chosen score 90 point-in-footprint, dist 0, area 447.3m2, margin 90. Outline main block plus north portico projection.
Chosen GERS `c66e792d-34be-438e-8dce-198b3f09daf9` v2, score 90.0, dist 0.0 m,
area 447.3 m², Overture height 4.5897216796875, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident point-in-footprint.
Anchor = footprint ring vertex-mean (-82.06399558, 32.39549385), never the NRHP point [-82.06409090999995, 32.39544551600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -3.5°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): main hip lowered (ridge 9.35 m), portico rebuilt as clean projecting volume - podium, four full-height Doric columns (r0.42 to 7.85 m), two brick pilasters, wide entablature box, pediment gable to 10.0 m - plus transom/sidelights and full-height flanking brick panels.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: roof form inferred low hip (not stated); portico is on far side in fixed render viewpoint.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 02000840 (Georgia j-ga12, independent judge, local only)

Scores: 2/3/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: full-height pedimented Doric portico is a mangled triangular fragment at the roof corner, not the north-front identity feature
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Two-story brick school mass and grouped 8/8 side windows (two groupings per floor) are attempted against Photos 1-2, but four Doric columns/two pilasters, wide entablature, double entry with transom/sidelights and flanking brick panels are not readable; inferred low hip dominates. Red-brick palette right in code. Point-in-footprint match (90.0) with portico projection in outline is secure.
Regression/detail check: Grouped windows regular but crammed/small; no signage invented. Rebuild portico as clean projecting pedimented volume.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Rebuilt full-height Doric portico is on the far side in the fixed render — only a pediment fragment shows behind the still-dominant hip — so the north-front identity feature and double entry do not read.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga12 (1921 two-story brick Neoclassical school, full-height pedimented portico with four Doric columns/two brick pilasters/wide entablature, double entry with transom/sidelights, full-height brick panels flanking entrance, west/east two groupings of five 8/8 sash per floor) and viewed Photos 1-2. Fresh render /tmp/rj-ga12/02000840-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — two-story block and lowered hip are cleaner, hip still dominates and roof form remains inferred. Openings/bays 3 — grouped 8/8 side windows now read strongly in two groupings per floor, though crammed/bow-tie; front entry/transom/sidelights not visible in this viewpoint. Features 3 — podium, four full-height columns, pilasters, entablature, pediment and flanking panels are modelled per stage-5, but legibility is unverified from the front. Materials/color 3 — red-brick palette right in code, washed pale. Footprint fit 4 — point-in-footprint match (90.0) with portico projection in outline, secure.
Regression/detail check: Grouped windows regular, no signage invented, no complexity without evidence. Next fix: front/orbit render check of portico and entry; reduce hip bulk so pediment leads the silhouette.
