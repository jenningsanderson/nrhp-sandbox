---
nrhp_ref: 80000902
name: La Veta Pass Narrow Gauge Railroad Depot
state: colorado
county: huerfano
city: La Veta
address: Off U.S. 160
gers_id: c69014e6-c0a8-4fb9-90de-d5599a31739c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.2036966
lat: 37.59315686666667
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000902
sculpt: sculpt.py
anchor:
  lon: -105.2036966
  lat: 37.59315686666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000975ef646084d5ac0da67df26edcb42404ea95cf2094d5ac0f1193f43eecb4240953e19880a4d5ac016b4da0deccb42407299e491094d5ac0b7c5466aebcb4240a8dd5449094d5ac0d47c957ceccb424013382394084d5ac01cb9c903eccb4240975ef646084d5ac0da67df26edcb4240
  bbox:
  - -105.2037678
  - 37.5931218
  - -105.2036302
  - 37.5932087
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000902 — La Veta Pass Narrow Gauge Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; L-plan simplified. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

One-story L-shaped stone depot stuccoed/painted white, north facade 3 bays, east/west 2 bays, south none, gabled shingle roof, small chimney, openings boarded with wooden slats. Photo 1 viewed: white gabled depot, boarded windows.

## Match decision

Chosen GERS `c69014e6-c0a8-4fb9-90de-d5599a31739c` v1, score 30.0, dist 10.0 m,
area 62.8 m², name None, sources ['OpenStreetMap']. nearest 10m assumptive; 'Old Depot' 485m2 at44.8m rejected oversize.
Anchor = footprint ring vertex-mean (-105.2036966, 37.59315686666667), never the NRHP point [-105.20382596699994, 37.59306358200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.8×8.1 m block on footprint axes (u at 157.4°,
   front at +v), gable_u roof, eave 3.6 m / total 5.4 m.
2. Openings/features: 3 front bays, 1 floor(s), features: chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.25, 0.24, 0.26, 1],
   texture stucco/stone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 80000902 La Veta Pass Narrow Gauge Railroad Depot

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: L-plan lost in rectangle and roof is an oversized steep plane dwarfing the small white stucco depot; boarded-slat openings and 3-bay north facade rhythm not legible.
footprintProblem: footprint 62.8m2 small; L shape in outline simplified to rectangle
