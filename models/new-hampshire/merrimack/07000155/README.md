---
nrhp_ref: 1835117
name: Dimond Hill Farm
state: new-hampshire
county: merrimack
city: Concord
address: 314 Hopkinton Rd.
gers_id: 57951f59-2bbd-49f7-98ff-a08316a78fd6
overture_version: 4
status: held
lon: -71.61750295
lat: 43.19109115
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000155
sculpt: sculpt.py
anchor:
  lon: -71.61750295
  lat: 43.19109115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000008b8862f286e751c0a802493371984540a95cf28986e751c06bb015d973984540d6abc8e880e751c0195cce00729845400caeb9a37fe751c02100dd3c7a9845409ad2fa5b82e751c0448e08217b9845400a43893b83e751c0e222f774759845409f72f15c84e751c094b3c1d3759845406f7b270b84e751c0996ac1e6779845401b1b704c85e751c045f69c4f789845407aaddfa785e751c03bde89fe75984540a987687487e751c0e19288957698454049db53cd87e751c04df38e5374984540c095ecd888e751c0c4c7ccaa749845406000e14389e751c08aa1e6f5719845408b8862f286e751c0a802493371984540
  bbox:
  - -71.617753
  - 43.1909546
  - -71.6171655
  - 43.1912576
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (merrimack-1 assumptive): merged house/shed/barn
  complex footprint; pavilion shallow and east angular bay occludes front bay, footprint
  fit 3 but mean below pass bar (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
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
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (merrimack-1 assumptive): merged house/shed/barn
    complex footprint; pavilion shallow and east angular bay occludes front bay, footprint
    fit 3 but mean below pass bar (JUDGE stage-5 re-judge)'
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000155 — Dimond Hill Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1892 2.5-story side-gable 5x3-bay clapboard house, rear ell, central entry porch with 2.5-story pedimented pavilion, 2/2 sash, 2 ridge chimneys, east angular bay; attached 50ft 1-story gable shed; 1882 90x40ft gable-front bank barn, metal roof, square ventilator. Photo 1 (looking NW) viewed: barn center, house left, shed right.

## Match decision

Identity: assumptive identity_held. REJECTED top candidates 020554b0/5fa20d97 (178/182m2, polygon-overlap only in 112-acre farm parcel, isolated houses NE). REASSIGNED 57951f59 722m2 merged complex: barn sub-block 13.9x28.5m = 40x90ft barn exactly, house+shed west. identity_held assumptive (merged footprint, dist 179m from NRHP point, inside NRHP polygon).
Chosen GERS `57951f59-2bbd-49f7-98ff-a08316a78fd6` v4, score 9.7, dist 179.0 m, area 722.0 m².
Anchor = footprint ring vertex-mean (-71.617502950, 43.191091150), never the NRHP point [-71.61657567000121, 43.192791764135684].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -13°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): five-bay front/centre door re-anchored on house block only (was spanning house+shed); pavilion rebuilt full-depth 2.5-storey pedimented over entry porch; east angular bay added glazed both floors; regular barn/shed openings, enlarged centred ventilator with weathervane.

Heights eave 7.0 m / total 10.5 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 07000155 Dimond Hill Farm
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 3/2/2/3/3 = 2.60
Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Front segment spans house+shed, shifting centre door/windows into shed; re-anchor five-bay front and pavilion on house block only and add east angular bay.
footprintProblem: merged
House/shed/barn sequence and 40x90ft barn sub-block support merged-complex identity inside NRHP polygon.
But modelled door at shed junction, pavilion is a shallow 0.4m-deep slab, and documented 2.5-story pedimented pavilion/east bay/SE porch are effectively missing.
Barn ventilator is small/offset with no cow weathervane; openings on barn/shed sparse. Regression: regular house rhythm broken by segment error.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Pavilion is still only 1.4 m deep and the east angular bay occludes the easternmost front bay; deepen pavilion and resolve bay/front overlap.
footprintProblem: merged
Five-bay front and centre door are re-anchored on the house block, pedimented pavilion and glazed angular bay added, barn/shed openings regularised, ventilator enlarged with weathervane.
SE porch remains absent and the weathervane is a crude arrow silhouette. Improvement from prior 2.60; regression is bay-over-window overlap, not added complexity without evidence.
