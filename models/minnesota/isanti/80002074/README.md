---
nrhp_ref: '80002074'
name: Isanti County Courthouse
state: minnesota
county: isanti
city: Cambridge
address: 237 2nd Ave., SW
gers_id: bc61d58a-6cd2-43a1-8714-18159a1cc7d4
overture_version: 2
status: finished
held_reason: null
lon: -93.22631915
lat: 45.57137557
eave_height_m: 7.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002074
sculpt: sculpt.py
anchor:
  lon: -93.22631915
  lat: 45.57137557
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007f619e3a7b4e57c093f6aba525c94640796d80e37c4e57c046fd3f9825c946406730a1dd7c4e57c094fce31824c94640667220da7d4e57c0c480801024c946400120ddbe7d4e57c0fdc5c7821dc94640df104f1b7a4e57c056f723a01dc946407a0327367a4e57c041fe881524c94640a3c453347b4e57c00542fc0d24c946407f619e3a7b4e57c093f6aba525c94640
  bbox:
  - -93.2264314
  - 45.5712131
  - -93.2262028
  - 45.5714614
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002074 — Isanti County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1887 two-story brick-veneered courthouse, rectangular with projecting north entrance pavilion, high steep mansard-like pavilion roof with small triangular dormers on exposed sides, dark grey slate roofs, three bays across/four deep, tall paired windows with stone sills, decorative brick belt courses between floors and under eaves, classical brick doorway with buff stone slab, lamp posts flanking entry (photo). Front north.

## Match decision

Chosen GERS `bc61d58a-6cd2-43a1-8714-18159a1cc7d4` v2, score 90.0, dist 0.0 m,
area 424.0 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 57.3; L footprint main 17.5x21.8m plus north pavilion fits. Identity confident.
Anchor = footprint ring vertex-mean (-93.22631915, 45.57137557), never the NRHP point
(-93.22641903799996, 45.57121808100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.8×27.4 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 7.2 m / total 9.4 m from nomination form and
photo proportion. Gaps/inference: Pavilion roof pyramid simplified mansard; lettering not modelled; rear additions not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — isanti 80002074

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3/3/3.5/4.5 = 3.50
Verdict: PASS
Largest discrepancy: pavilion mansard dormers only one token north dormer; tall paired windows modelled as single wide openings
footprintProblem: none

Critique: Rectangular brick block with projecting north pavilion, steep pyramidal/mansard pavilion roof, belt courses, doorway slab and lamp posts match photo. Detail: regular 3x4 bay rhythm, dormer detail weak, no spurious chimney.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
