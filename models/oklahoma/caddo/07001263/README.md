---
nrhp_ref: '07001263'
name: First Baptist Church (Colored)
state: oklahoma
county: caddo
city: Anadarko
address: Jct. of E. Washington Ave. and NE Fifth St.
gers_id: 4c36d0ef-c2e6-4da9-845c-4b3bee8c5b2e
overture_version: 4
status: finished
held_reason: null
lon: -98.23733595
lat: 35.07815605
eave_height_m: 4.3
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001263
sculpt: sculpt.py
anchor:
  lon: -98.23733595
  lat: 35.07815605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d6ac33be2f8f58c0fe21a23d038a41405840fc57318f58c0f2e9b12d038a41404c080c48318f58c00d9a4ccbfe894140ca7443ae2f8f58c018d23cdbfe894140d6ac33be2f8f58c0fe21a23d038a4140
  bbox:
  - -98.2373867
  - 35.0780882
  - -98.2372852
  - 35.0782239
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001263 — First Baptist Church (Colored)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1914 one-story rusticated/paneled-face concrete block church, partially whitewashed, steeply pitched asphalt front-gable roof with short boxed eaves, tall central square front tower with pyramidal roof containing entry with pointed-arch transom, symmetrical pointed-arch 2/2 windows flanking tower, four pointed-arch windows each side elevation, rear window + door, cornerstone at NE corner; noncontributing outhouse SW not modelled. Photos 1-8 viewed.

## Match decision

Chosen GERS `4c36d0ef-c2e6-4da9-845c-4b3bee8c5b2e` v4, score 39.3, dist 0.7 m,
area 131.7 m², sources Microsoft ML Buildings, margin 24.2.
score 39.3, dist 0.7m, margin 24.2 over neighbour at 24.9m; 8.9x14.8m rectangle fits small rectangular church plan, front at north (+v).
Anchor = footprint ring vertex-mean (-98.23733595, 35.07815605), never the NRHP point
(-98.23734071299998, 35.07822962800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°,
   u -4.5..4.5 m, v -7.4..7.4 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, awnings/porch/turret/signage as documented;
   lettering not modelled.

Heights eave 4.3 m / total 9.4 m from nomination description and
photo proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient (for 100002874, photos embedded in Text PDF; Photos PDF not digitized).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3.5/3/3/3.5/4 = 3.40; Verdict: HELD.
Largest discrepancy: central tower pyramidal roof/entry pointed-arch transom read weak (tower behind roof in render); side pointed-arch windows sparse.
Fix: Tower widened/raised with larger pyramidal cap and finial, corner buttresses, pointed-arch entry enlarged plus tower windows on three faces, side/front pointed windows enlarged to four per side. Cornerstone enlarged (lettering not modelled).
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 07001263 First Baptist Church (Colored)
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-3 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: central tower pyramidal roof/entry pointed-arch transom read weak (tower behind roof in render); side pointed-arch windows sparse.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Concrete-block front-gable church, symmetrical flanking windows and footprint fit photos. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: tower silhouette present; pointed windows regular, cornerstone detail absent; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: tower/pointed-arch entry and side windows now read; lettering absent.
footprintProblem: none
