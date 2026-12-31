---
nrhp_ref: '84000855'
name: Trinity Episcopal Church
state: delaware
county: new_castle
city: Wilmington
address: 1108 N. Adams St.
gers_id: 4c9a7e3e-eae5-4729-a9ab-0de3f324a3aa
overture_version: 2
status: held
lon: -75.55484174285714
lat: 39.75021751714286
eave_height_m: 7.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000855.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000855.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000855
anchor:
  lon: -75.55484174285714
  lat: 39.75021751714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000240000004c32175d83e352c0eda2433b02e043406bc7c33181e352c09237651305e0434007f41d577ee352c0e4e198c008e043405a3794907ee352c0906d742909e04340a21a40097de352c0fa319c210be0434073dbbe477de352c00cf9b1930be04340b543b2367ce352c0a6892df30ce0434072aa10ea7de352c0b6ba9c1210e04340bf44bc757ee352c0b7d4415e0fe04340429605137fe352c0b644d37e10e04340cbbe2b827fe352c0e00b38f00fe04340b9f479d67fe352c022437d810fe04340b8509e1e80e352c03f42830310e04340be384c8f81e352c05e3354200ee043405340daff80e352c0b8f41e1d0de04340763e970483e352c08a0629780ae043403ade2e4583e352c05a0cc3ec0ae04340bdea5cac83e352c0bf8fb4650ae043409fffc30284e352c0428875f409e04340c953fb1983e352c09159075108e04340217f1fc484e352c0c730822106e04340a4d0686185e352c04a230b3d07e0434026f103a186e352c098f49c9905e0434068fa360e86e352c0e078889004e0434073b9c15087e352c0db4bbfe902e0434097d75b1487e352c04602b27c02e043406df6515788e352c0ac1512d500e0434068b27f9e86e352c01962abbafddf43409ef6ef5586e352c060b24c1afedf4340e61eb70485e352c073e1f6bafbdf43409f44df3884e352c055dcb8c5fcdf43406fd4af1985e352c02552e45afedf4340b7e56db683e352c0d0a9752c00e043403494241983e352c0b9f71510ffdf434082621a3c82e352c0e2e6543200e043404c32175d83e352c0eda2433b02e04340
  bbox:
  - -75.5551966
  - 39.7498697
  - -75.5544564
  - 39.7505034
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000855 — Trinity Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Late-19th-c. Gothic Revival after English parish churches: cruciform main body, nave oriented north, rectangular chapel at south end, grayish-white Avondale limestone random coursed rock-faced ashlar, blue-gray Pennsylvania slate gable roof, one-story body, three-story square west tower (1925) with single tall pointed spire + four finials, pointed-arch doors/windows, strip buttresses capped with finials, pinnacles; rectory/parish house adjoining (Photos 1-3).

## Match decision

Top candidate exact name, score 49.6, dist 15.4 m, but 1521 m2 footprint is merged church+chapel+parish house/rectory (NumCBldg 2); modelled as church SW + parish range NE within footprint, anchor unverified. Chosen GERS 4c9a7e3e-eae5-4729-a9ab-0de3f324a3aa v2, score 49.6,
dist 15.4 m, area 1521.2 m2, Overture name "Trinity Episcopal Church",
height 9.155790328979492, evidence ['dist 15.4m', "name-sim 1.00 'Trinity Episcopal Church'"]. NRHP point [-75.55524613999995, 39.74985831500004]
(never the anchor). Anchor = footprint ring vertex-mean (-75.55484174285714, 39.75021751714286), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands and
   documented features; lettering/relief not modelled.

Heights: eave 7.0 m, total 26.0 m. One-story nave eave 7.0/ridge 12.0 m; three-story tower with tall spire to 26.0 m from Photos 1,3 proportions; Overture height 9.16 m is below spire, not total. Parish house eave 8.0/ridge 11.5 m.
Uncertainties: Church/parish split within merged footprint inferred from Photos 1-2; spire height from photo proportion; transept/chapel positions regularised.

## Stage-5 fix (NF27)

Parish house shrunk from detached 36x22 m hip-roofed barn to subordinate connected 24x12 m two-storey range (eave 6.0/ridge 9.6 m, steep slate gable, overlapping chapel end), canted-bay block + twin arched doors + regular casements per Photos 1-2. Spire rebuilt tall/slender: broach 16-18.2 m + narrow pyramid (half-width 2.05 m) to 29.0 m total (was squat half-width 3.3 m to 26 m), Photo 3. candidate.gltf = rounds/stage-5.gltf (cmp verified); render checked.

## Judge reviews

# Judge — 84000855 Trinity Episcopal Church (separate critical judge NJ25, did not sculpt)

Final scores: 2.5/3.5/3.5/4.0/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Parish house/rectory is a vast disconnected hip-roofed barn (36x22 m, gap from chapel) that dwarfs the cruciform church; tower spire is a squat pyramid versus the tall slender spire in Photo 3.
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Materials judged on sculpt WALL palette/texture (renderer ignores wall texture and shows beige).

Justification: Massing/roof: nave, transept, chapel and west tower recognisable, but merged-complex massing is stretched linearly and the parish range form is unsupported by Photos 1-2. Openings/bays: pointed nave/transept/chapel and tower lancets regular; parish fenestration generic. Features: strip buttresses with finials, tower finials and pinnacles present, a real identity strength. Materials/color: greyish-white limestone palette/stone texture and blue-grey slate roof correct. Footprint fit: 1521 m2 footprint merges church+chapel+parish house (NumCBldg 2); church/parish split inferred and not convincingly rooted.

Identity: Correct complex, but merged footprint; church identity clear, parish portion unverified.

## Re-judge NR20 (separate judge, did not sculpt/fix; stage-5 candidate rendered, cmp candidate=stage-5)
Re-judge scores: 3.5/3.5/3.5/4.0/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Merged 1521 m2 footprint (church+chapel+parish house, NumCBldg 2) still roots the model only by an inferred church/parish split, and the complex remains a long linear stretch.
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Justification: Stage-5 fix verified in render, no regression: spire now tall/slender (broach + narrow pyramid to 29 m, Photo 3) replacing squat pyramid, and parish house shrunk from detached 36x22 m hip barn to subordinate connected 24x12 m steep-gabled range with canted-bay block, twin arched doors and casements (Photos 1-2) — massing 2.5->3.5. Openings/features unchanged strengths: pointed nave/transept/chapel/tower lancets, strip buttresses with finials, tower finials/pinnacles. Materials on palette: WALL [0.62,0.58,0.52] stone texture reads warm mid-grey, somewhat darker/warmer than greyish-white Avondale limestone, but ROOF blue-grey slate is correct — 4.0 retained. Footprint fit unchanged 2.5: merged polygon, split inferred, anchor unverified; below pass gate despite improved model.
Identity: Correct Trinity complex; church identity clear, parish portion placement unverified within merged footprint.
