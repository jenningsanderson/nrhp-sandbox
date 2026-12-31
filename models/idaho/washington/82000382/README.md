---
nrhp_ref: '82000382'
name: Varian, B. S., House
state: idaho
county: washington
city: Weiser
address: 241 Main St.
gers_id: 2c9a02e1-9f97-4fe6-a788-1e89dbe213b0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.973085875
lat: 44.2470503
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000382
sculpt: sculpt.py
anchor:
  lon: -116.973085875
  lat: 44.2470503
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000023b2593f473e5dc0bfb277eba11f46402e5adb6f483e5dc0560e2db29d1f46404da7d0d4463e5dc0ce44c7c49c1f4640779fe3a3453e5dc037e911fea01f464023b2593f473e5dc0bfb277eba11f4640
  bbox:
  - -116.9731712
  - 44.2469717
  - -116.9730005
  - 44.2471289
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000382 — Varian, B. S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Large one-and-a-half-story bungalow, cross and front-facing gables, completely square-shingle veneered, projecting gable eaves on large figure-four brackets, inset cross-facade front porch, open terrace right front with low shingled walls, entry/living porches right rear, band of five four-over-one living-room sashes in square bay into porch, gable triple twelve-over-one window with peaked lintel/window box, flanking square nine-light windows, tiny attic light, full-length side windows, brick exterior chimney east side with mantle windows, 36x54 ft perimeter. Photo view from north-northeast.

## Match decision

Chosen candidate 0 score 39.4 (>=34) dist 0.6m area 129.5m2, margin 7.1; footprint 8.4x15.4m vs documented 11x16.5m (inset porch/terrace excluded). No duplicate GERS; this GERS appears as distant candidate for Kurtz house, not a claim.
Anchor = footprint ring vertex-mean (-116.973085875, 44.247050300), never the NRHP point
(-116.97306965899998, 44.246966548000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 158°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 8.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.42, 0.3, 0.22, 1], roof [0.3, 0.26, 0.22, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture shingle-wall.
Gaps: Inset porch/terrace within footprint width approximate; window-box balustrade simplified. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.90, footprint fit 3, footprintProblem too-small (merged recorded as too-big where applicable; cap stands, quality improved only). Inset porch/terrace made legible: five individual living-room sashes, square posts, low shingled porch/terrace walls with step gap, porch roof plane, triple gable sash, figure-four brackets, added side/rear openings. Footprint cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3/2.5/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Inset cross-facade porch, open terrace and five-sash living-room bay are essentially absent, leaving long blank shingled walls and scattered small windows; 129.5 m2 footprint is under the documented 36x54 ft perimeter, capping fit.
footprintProblem: too-small

Final scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Five-sash bay, terrace posts and shingle veneer now read, but inset porch is weak under the huge roof and the footprint is under the documented 36x54 ft perimeter.
footprintProblem: too-small
