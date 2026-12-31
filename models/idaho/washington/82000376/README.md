---
nrhp_ref: '82000376'
name: Kurtz-Van Sicklin House
state: idaho
county: washington
city: Weiser
address: 439 W. 3rd. St.
gers_id: 90edd979-3848-4299-aba2-7d29f215a376
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.973304813
lat: 44.24704825
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000376
sculpt: sculpt.py
anchor:
  lon: -116.973304813
  lat: 44.24704825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000045c4831c4a3e5dc068efe76f9d1f4640d45059034a3e5dc00943d3c89d1f464057772cb6493e5dc0a3d9869b9d1f4640f9d04f82483e5dc09b38b9dfa11f464080947dfc4a3e5dc0ac414e4ea31f464015dbee2f4c3e5dc0b5e21b0a9f1f4640df991ab24b3e5dc0b586f7c19e1f4640500d45cb4b3e5dc014330c699e1f464045c4831c4a3e5dc068efe76f9d1f4640
  bbox:
  - -116.9734001
  - 44.2469921
  - -116.9731756
  - 44.2471712
publishable: false
footprint_problem: unsure-match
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

# 82000376 — Kurtz-Van Sicklin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-and-a-half-story frame house veneered red brick below/shaped shingles above, SE corner Third/West Main; broad angular wraparound porch from NW front across front and down east side (low brick walls, stone foundation), hip-and-ridge main block with shallow gabled outsets/dormers all elevations, front outset square above/beveled parlor bay below, west bay balcony, east beveled bay, upper story flares, elongated roof over east elevation with short second-story windows, triangular apex lights, two-story porch addition SW. Separate hip-roofed brick garage right rear not modelled. Photos from northeast and northwest.

## Match decision

Chosen candidate 0 score 36.0 (>=34) dist 4.0m area 212.8m2, margin only 3.3 over candidate 1 (223.5m2) so flagged close; candidate 2 (48.8m2) is garage-scale, rejected as house. No duplicate GERS (candidate 3 is Varian house).
Anchor = footprint ring vertex-mean (-116.973304813, 44.247048250), never the NRHP point
(-116.97344537199996, 44.24705666800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -112°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 5.6 m / total 8.8 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.52, 0.26, 0.19, 1], roof [0.32, 0.29, 0.26, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Close candidate margin; wraparound porch simplified to front+east strips; shaped-shingle patterns not modelled. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.90, footprint fit 3, footprintProblem unsure-match (merged recorded as too-big where applicable; cap stands, quality improved only). Brick lower / shaped-shingle upper split with flared shingle band, beveled parlor and east bays, enlarged dormers, low brick porch walls, many added upper/side/rear openings. Match cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/2.5/3/2.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Upper-storey openings are sparse and the shaped-shingle/brick two-tone veneer renders uniform red brick, so the angular wraparound porch and beveled bays barely read; match margin over the next candidate is only 3.3, capping fit.
footprintProblem: unsure-match

Final scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Brick/shaped-shingle two-tone and wraparound porch improved over stage 3, but beveled bays barely read under the oversize roof and the match margin is thin.
footprintProblem: unsure-match
