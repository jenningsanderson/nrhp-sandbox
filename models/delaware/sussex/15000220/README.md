---
nrhp_ref: '15000220'
name: Hebron Methodist Protestant Church and Cemetery
state: delaware
county: sussex
city: Georgetown
address: 18282 Seashore Hwy.
gers_id: d4f66e4f-e8f5-4cfb-b4e8-6c87b7ec2656
overture_version: 4
status: finished
lon: -75.42847830000001
lat: 38.698053019999996
eave_height_m: 4.6
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000220
anchor:
  lon: -75.42847830000001
  lat: 38.698053019999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000813683096ddb52c0e9dfe46d5b594340938a6b216ddb52c08097be7c575943408ea559ea6adb52c0d367075c575943407c5171d26adb52c03cb02d4d5b594340813683096ddb52c0e9dfe46d5b594340
  bbox:
  - -75.4285358
  - 38.6979785
  - -75.4283949
  - 38.6981027
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.5
  - 4.0
  - 4.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: e6d4e09b-d691-4fb9-a3cb-a22199eabd10
  judge_agent: 09cff834-b4b0-4ccc-840c-606ffefd7b62
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000220 — Hebron Methodist Protestant Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, held for judging.

## Evidence

NPS Text Section 7 + embedded Photos 01-04 in Text PDF viewed; separate Photos PDF not digitized. Cemetery not modelled. No Mapillary needed.

Evidence: NPS Text Section 7 + embedded Photos 01-04 viewed (separate Photos PDF not digitized). Built 1888 (summary says 1881; cornerstone/text 1888), vernacular Greek Revival, rectangular one-story frame, asphalt-shingled gable-front roof with partial returns, parged brick foundation, painted wood clapboards, 30 ft north front/rear and 40 ft sides, center double-door entrance with multi-pane colored-glass transom, gable window with peaked molded lintel below apex, corner pilasters with plain capitals, three elongated nine-over-nine (now replacement) windows each east/west side with molded lintels, narrow brick chimney piercing roof on both east and west elevations, south rear central apse (narrow altar addition) with four-over-four windows each side, cemetery adjoining (not modelled).
MATCH: chosen top candidate point-in-footprint; footprint 155.9 m2 rectangle 11.8x13.3 m vs documented 9.14x12.19 m + apse, so ML rectangle is oversize/simplified and swallows the apse. Documented block modelled centered on footprint width, north front on footprint north edge, apse to footprint south edge; anchor unverified.

## Match decision

Chosen GERS d4f66e4f-e8f5-4cfb-b4e8-6c87b7ec2656 (version 4), score 90.0, dist 0.0 m,
area 155.9 m2, Overture height 4.599586486816406, name None,
evidence ['point-in-footprint', 'dist 0.0m'], sources ['Microsoft ML Buildings']. Identity confidence: confident — point-in-footprint, score 90, isolated rural church, form/dimensions converge.
Rejected candidates: [('44c4f887', 0.0, 93.1, 130.1, None), ('eaf467be', 0.0, 112.4, 110.6, None), ('94993e2e', 0.0, 103.1, 89.1, None), ('63e41232', 0.0, 135.6, 113.8, None)]
Anchor = footprint ring vertex-mean (-75.42847830000001, 38.698053019999996), never the NRHP point [-75.42847799999998, 38.69801800000005].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, pilasters/sign/steps as documented; lettering not modelled.

Form: White clapboard gable-front church 30x40 ft, double door + colored transom, gable window, 3 tall windows/side, south apse with side windows, corner pilasters, twin slope chimneys, dark asphalt roof.
Heights: eave 4.6 m, total 7.7 m. Eave 4.6/ridge 7.7 m from Photos 01-04 proportion on documented 30-ft front; Overture height 4.60 m matches eave, not ridge.
Footprint problems: Footprint rectangle oversize (155.9 vs ~111 m2 + apse) and apse swallowed; documented dimensions used inside it. Anchor unverified.
Uncertainties are labelled in the sculpt.py docstring; unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge review — 15000220 Hebron Methodist Protestant Church and Cemetery (independent judge, did not sculpt)

Evidence viewed: NPS Text Section 7 + embedded Photos 01-04 (north front, both side elevations with apse and slope chimneys, rear); README + sculpt.py; fresh render of candidate.gltf. Renderer tan walls are an artifact (texture ignored); embedded clapboard texture averages (221,221,213), matching the white painted clapboards. Cemetery correctly not modelled.

Final scores: 4.5/4.5/4.0/4.5/3.5 = 4.2
Verdict: PASS
Largest discrepancy: Foundation/apse slightly overhang the oversize footprint rectangle and the apse ridge (4.9 m) pokes above the main eave (4.6 m) where photos show it at/below eave height — trim both inside the footprint; chimneys should be brick-red, not dark accent.
footprintProblem: too-big

Identity: Confident — right building. Point-in-footprint, isolated rural church, documented 30x40 ft block + south apse converge with the footprint; rejected candidates are 93 m+ away. The ML rectangle (155.9 m2) is oversize vs ~111 m2 + apse and swallows the apse, hence too-big, but identity is not in doubt.

- Massing/roof 4.5: One-story gable-front block at documented dimensions, steep asphalt roof with overhang, narrow south apse with its own gable — proportions match Photos 01-04 well. Apse ridge slightly high; partial gable returns only suggested by the cornice band.
- Openings/bays 4.5: Center double door + transom, gable window, three elongated side windows per side at regular rhythm, and apse side windows all match Section 7/photos. Gable window is arched where the photo shows a rectangular sash with peaked molded lintel; colored transom glass not distinguished.
- Features 4.0: Corner pilasters, eave cornice band, entry steps, church sign, and twin slope chimneys near the front are present as documented. Chimney color/material wrong (dark vs narrow brick), cornerstone and ramp/railings omitted (acceptable at this scale).
- Materials/color 4.5: White clapboard texture, dark asphalt roof, and trim contrast match photos. Foundation is pale trim rather than parged brick.
- Footprint fit 3.5: Documented dimensions modelled inside the oversize rectangle, north front on the footprint edge, apse to the south edge; width is correctly narrower than the ML rectangle. Foundation slab marginally exceeds the rectangle depth and the anchor is unverified, keeping this below 4.
