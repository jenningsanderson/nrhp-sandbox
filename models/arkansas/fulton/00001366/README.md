---
nrhp_ref: '00001366'
name: Saddle Store
state: arkansas
county: fulton
city: Saddle
address: AR 289
gers_id: 771876ec-e711-4c03-b674-66eaeeaf21cd
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -91.63742245
lat: 36.35876665
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001366
sculpt: sculpt.py
anchor:
  lon: -91.63742245
  lat: 36.35876665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c29db069cae856c09ae0e533ea2d42404b53a97ecae856c092b5e10bee2d42407aa05fa5cce856c0a4c4aeeded2d4240f1ea6690cce856c0acefb215ea2d4240c29db069cae856c09ae0e533ea2d4240
  bbox:
  - -91.6374906
  - 36.3587062
  - -91.6373543
  - 36.3588271
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001366 — Saddle Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1916 two-story plain-traditional general store, rectangular plan raised continuous concrete foundation/partial basement, flush horizontal board siding, moderately pitched metal gable roof, interior metal flue near SE corner. Front south: pair 1/1 windows flank double-door entry, 6 concrete stairs in cast concrete porch, second story two matching window pairs; west no 1st-floor windows, 2nd two pairs + basement entrance; east no 1st windows, 2nd three singles + 2nd-story door SE (stair removed). Signage GULF / Saddle Store / Pepsi / Gold Crown (bands modelled, lettering not). Outbuilding/privy contributing, not modelled. Text PDF; Photos PDF not digitized, photos in Text PDF.

## Match decision

Chosen GERS `771876ec-e711-4c03-b674-66eaeeaf21cd` v4, score 30.9, dist 9.1 m,
area 152.8 m², sources Microsoft ML Buildings. nearest score 30.9 dist 9.1m area 152.8m2, next candidate 278.6m away; isolated building on AR 289 east side. Assumptive nearest, identity_held but strong isolation.
Anchor = footprint ring vertex-mean (-91.63742245, 36.35876665), never the NRHP point
(-91.63738660899998, 36.358626678000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×11.8 m on footprint axes (u at 88°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.
5. Judge fix (HELD 3.2): removed undocumented red accent (windows/doors/flue now neutral dark), signage is a pale blank board (GULF/Saddle Store/Pepsi/Gold Crown lettering not modelled), undocumented rear door removed. Awaiting separate re-judge.

Eave 6.8m/total 9.2m two storeys on raised foundation + moderate gable; ML height 4.2m disregarded. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 00001366 Saddle Store

Scores: 4/4/3/2/3 = 3.2
Verdict: HELD
Largest discrepancy: Red accent is applied to windows/doors and a blank signage band, overwhelming the documented flush board siding and turning Gulf/Pepsi/Gold Crown signage into an undocumented red stripe with no lettering.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: Section 7 text, Photos PDF not digitized. Two-storey rectangular store, raised concrete foundation/porch/steps, moderately pitched metal gable, front paired windows flanking double door, second-storey front pairs, blank first-floor sides with upper pairs/triples, SE second-storey door, west basement entry and SE metal flue are modelled. Rear door is undocumented. Identity assumptive but isolated nearest candidate. Regression/detail: windows regular, flue (not masonry chimney) correct, no dormers; colour/signage detail is the regression.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.

## Re-judge (stage-5 fix)

Final scores: 4/4/3/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Documented GULF/Saddle Store/Pepsi/Gold Crown signage is now only a pale blank board with no lettering, and flush board siding/paint colour remain illegible; identity is still assumptive nearest.
footprintProblem: none

Regression check vs stage-3: candidate.gltf = rounds/stage-5.gltf, re-rendered; undocumented red windows/doors/flue/signage stripe and rear door removed, neutral dark openings/flue and pale signage board substituted. Window rhythm, porch/steps, SE second-storey door and metal flue (not masonry chimney) retained; no dormers/signage lettering invented. Improvement real but below 3.5 pass bar.
