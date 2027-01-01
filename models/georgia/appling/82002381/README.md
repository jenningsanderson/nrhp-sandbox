---
nrhp_ref: '82002381'
name: Deen, C. W., House
state: georgia
county: appling
city: Baxley
address: 413 N. Main St.
gers_id: 861ade2e-8a47-4b41-a4c8-3ba889a1b3f2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.34846355
lat: 31.78075236
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002381
sculpt: sculpt.py
anchor:
  lon: -82.34846355
  lat: 31.78075236
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007f15e0bb4d9654c0c48a64d9ddc73f40ae0caa0d4e9654c067c2e567d9c73f402704615d4b9654c0bce01d2ad7c73f40984c158c4a9654c057389380e2c73f4020555e3c4d9654c0021a5bbee4c73f40208370604d9654c0801365cae2c73f4055aa9f924e9654c0681316cbe3c73f40b43c0fee4e9654c0820b68d8dec73f407f15e0bb4d9654c0c48a64d9ddc73f40
  bbox:
  - -82.3485675
  - 31.7806269
  - -82.3483
  - 31.7808341
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002381 — Deen, C. W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/3/2/3/3 = 2.80 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence

1894-97 two-and-half-story Queen Anne frame house, weatherboard first floor, decorative staggered/imbricated/fishscale shingles above and in gables, hip roof with five projecting gables (two front, one each other side), four corbeled brick chimneys, one-story porches wrap front/south/rear with paired bracketed columns and turned railing, second-story front balcony with French door over central entrance, bay windows flanking entrance, porch-roof pediment, rear kitchen ell. Photo 1 front/south viewed.

## Match decision

Chosen score 46.5, dist 11.4m, area 376.0m2, name-sim 0.71 'C. W. Deen House', margin 25.7. Outline includes wrap porch and rear ell projection; main block inset from porch footprint.
Chosen GERS `861ade2e-8a47-4b41-a4c8-3ba889a1b3f2` v2, score 46.5, dist 11.4 m,
area 376.0 m², Overture height 4.115627288818359, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident name+distance.
Anchor = footprint ring vertex-mean (-82.34846355, 31.78075236), never the NRHP point [-82.34820762299995, 31.780690035000077].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 76.1°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): token dormers replaced by five projecting gables (two front, one each other side; walls 3.8-7.45 m, gable roofs to 9.75 m, sash + arched gable windows), cylindrical bay windows with cone caps flanking entrance, second-story balcony platform/rails enlarged around French door.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: decorative shingle contrast palette-only; paired bracketed columns/turned railing simplified.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 82002381 (Georgia j-ga12, independent judge, local only)

Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: five projecting gables, second-story balcony/French door and bay windows flanking entrance are missing or token under a plain hip roof
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Two-and-half-story frame mass, hip roof, four corbeled chimneys and wrap porch read against Photo 1, and front/side windows are present. Queen Anne identity is weak: decorative shingle/weatherboard contrast is palette-only, paired bracketed porch columns/turned railing and porch-roof pediment are simplified, rear ell not clear. Pale wood palette plausible. Named match (46.5, 11.4 m); footprint includes wrap porch/ell, main block inset as documented.
Regression/detail check: Windows regular, chimneys four and correctly placed in principle; small front dormer is not a substitute for five gables, no signage invented.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Five projecting gables and balcony now exist, but bay windows flanking the entrance, French door/balcony and paired bracketed porch columns/turned railing still do not read under the dominant hip and porch roofs.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga12 (2.5-story Queen Anne frame house, hip roof with five projecting gables — two front, one each other side — four corbeled chimneys, wrap porches, second-story balcony/French door, bay windows flanking central entrance, porch-roof pediment, weatherboard first floor/decorative shingles above, rear kitchen ell) and viewed Photo 1. Fresh render /tmp/rj-ga12/82002381-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — gables, hip, wrap porch, rear ell and chimneys read in principle; hip/porch roof planes still dominate the front. Openings/bays 3 — front/side sash and gable windows present and regular, several clipped, bay-window glazing not legible. Features 3 — balcony platform/rails enlarged and gables/bays modelled; porch pediment, paired columns and turned railing simplified. Materials/color 3 — pale wood/dark roof plausible, decorative-shingle vs weatherboard contrast remains palette-only/absent. Footprint fit 3 — named match (46.5, 11.4 m); outline includes wrap porch/ell with main block inset.
Regression/detail check: Gable windows regular, chimneys present, token dormers correctly replaced rather than added to; no signage invented. Next fix: make bay windows, balcony/French door and porch detail legible and differentiate shingle/weatherboard surfaces.
