---
nrhp_ref: 84002075
name: Yerington Grammar School
state: nevada
county: Lyon
city: Yerington
address: 112 N. California St.
gers_id: c632c753-5147-47f6-bf00-a4fdb8c30f7e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.16001975
lat: 38.98414015
eave_height_m: 8.8
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002075
sculpt: sculpt.py
anchor:
  lon: -119.16001975
  lat: 38.98414015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d447e00f3fca5dc08680327cfa7d4340ce42f1193fca5dc029e6c52ef67d4340943314773cca5dc0b26dac1ff67d43409a38036d3cca5dc00f08196dfa7d4340d447e00f3fca5dc08680327cfa7d4340
  bbox:
  - -119.1601014
  - 38.9840736
  - -119.1599381
  - 38.9842067
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002075 — Yerington Grammar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1912 Yerington Grammar School, 2.5-story masonry Italianate/Renaissance Revival, T-plan (rear addition), hip main roof + gable side pavilions with pediments, bracketed cornice, central hip cupola with finial, 2 brick chimneys, rusticated concrete 1st floor + belt course, brick 2nd floor, stucco pediments, west facade symmetric: central entry double door, triple window above, pedimented dormer with louver + PUBLIC SCHOOL 1912, pavilions 3 windows each floor. Photo 1 west elevation.

Heights: Eave 8.8/cupola 15.9 m: 2.5-story school + cupola, Photo 1 proportions.

## Match decision

FRAGMENTED: top cand0 36.5 m2 shed rejected by size; cand2 203.3 m2 (score 28, 12 m) chosen as largest fragment, cand1 128.9 + cand0 are adjacent fragments of same school cluster (extent ~24x46 m). Model full school centred SE of cand2 anchor (offset u+4,v-13), facade west (-u), width N-S. Anchor unverified/fragmented flagged.
Chosen candidate index 2: score 28.0, dist 12.0 m, area 203.3 m2,
name None, evidence ['dist 12.0m']. Anchor = footprint ring vertex-mean
(-119.16001975, 38.98414015), never the NRHP point [-119.15989793299997, 38.98397074500008].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 2.40, largest: sparse openings, low/mangled cupola, fragmented footprint): west rhythm restored (pavilions 3 windows/floor with pediment discs, triple window, entry portico), taller cupola with finial, pedimented louver dormer with signage band, rusticated first floor vs brick second, side/rear windows both floors. Fragmented-cluster extent/anchor still flagged, model centred on cluster as before. Regression: symmetric pavilion rhythm, no added irregular detail. Awaiting independent re-judge.

## Judge reviews

# Judge — 84002075 Yerington Grammar School

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 3/2/2.5/2.5/2
Final scores: 3/2/2.5/2.5/2 = 2.40
Verdict: HELD
Largest discrepancy: Sparse openings and low/mangled cupola/roof spikes vs symmetric pavilions with 3 windows/floor, pedimented dormer and tall cupola; fragmented footprint
footprintProblem: one-of-several

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Restore west-facade bay rhythm (pavilions 3/floor, triple window, entry), taller hip cupola+finial, pediments/dormer/signage, rusticated 1st/brick 2nd materials; resolve fragmented cluster extent/anchor.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Fragmented-cluster footprint/anchor unresolved; roof junctions mangled and cupola boxy/windowless vs tall hip cupola in photos
footprintProblem: one-of-several
Regression vs stage-3: pavilion 3-per-floor rhythm, triple window/entry, dormer/signage, rusticated-vs-brick floors and taller cupola improved; symmetric rhythm retained, roof complexity still defect.
