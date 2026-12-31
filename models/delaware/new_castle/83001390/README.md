---
nrhp_ref: '83001390'
name: Joseph Chandler House
state: delaware
county: new_castle
city: Centreville
address: 5826 Kennett Pike
gers_id: 85e749ca-8bc6-41fd-977b-6da006d24d11
overture_version: 1
status: finished
lon: -75.618952275
lat: 39.823990262500004
eave_height_m: 6.3
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001390.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001390.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001390
anchor:
  lon: -75.618952275
  lat: 39.823990262500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000089ff7109ee752c09f27f96c78e94340f0ccba359fe752c0e6632df477e94340f01472a59ee752c029bb4f4475e94340e76157499ae752c04c8bfa2477e943408d2d5ff29ae752c03f479a2e7ae943400ff2d5e99be752c08683ceb579e9434051e1630b9ce752c03f479a2e7ae9434014eef0329ee752c0cebf023d79e94340089ff7109ee752c09f27f96c78e94340
  bbox:
  - -75.6190924
  - 39.8238912
  - -75.6187919
  - 39.8240412
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 83001390 — Joseph Chandler House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text: 'five-bay, two and one-half story, center hall plan'; 1935 'brick and stone wings which flank both sides of the original stone dwelling'; 'oriented towards the south'. Photos p.1 facade: stone main block, 2 dormers, black shutters, center door, flanking lower wings (west 2-story, east lower). Text PDF is continuation/significance only; description from photos+significance.

## Match decision

Top candidate chosen: exact name 'Joseph Chandler House', point-in-footprint, score 106.7, dist 0.0 m, area 267.0 m2. Footprint ANG16: main u-5.8..6.0, west wing u-11.9..-5.8, east wing u6.0..11.8, south facade v=-8.1.
Identity confidence: confident (exact name + point-in-footprint). Chosen GERS 85e749ca-8bc6-41fd-977b-6da006d24d11 v1,
score 106.7, dist 0.0 m, area 267.0 m2,
Overture height None, sources ['OpenStreetMap'], name "Joseph Chandler House",
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.67 'Joseph Chandler House'"]. NRHP point [-75.61882979299997, 39.82395877400006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.618952275, 39.823990262500004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.3 m, total 9.2 m. Main eave 6.3/ridge 9.2 m (2.5-story, Photos p.1 proportions); wings lower.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 83001390 Joseph Chandler House (NJ24, separate critical judge, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: The 1935 brick-and-stone flanking wings are given the main block's single stone palette/texture, so the documented material change at the wings does not read.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — exact Overture name "Joseph Chandler House", point-in-footprint at 5826 Kennett Pike, south-facing five-bay form matches Photo 1.

Justification: Cached nomination text (continuation/significance only) and Photo 1 in cache-NC23 checked; candidate rendered to judge-scratch-NJ24/render-83001390.png and viewed. Massing 4.0: 2.5-story stone main block with gable roof, lower two-story west wing and still lower east wing reproduce the stepped flanking composition. Openings 4.0: regular five-bay south facade with center door, two dormers, three-bay west wing and two-bay east wing; rear three bays are inferred. Features 3.5: black shutters, eave band, steps and ridge chimneys present; door surround/fanlight detail from the photo is crude and wing shutters are only partly carried through. Materials 3.5: light stone palette/texture, dark roof and near-black accent are right for the main block (renderer shows wall texture as beige; palette judged from sculpt.py WALL/ROOF/ACCENT), but brick in the wings is not differentiated. Footprint 4.0: 267.0 m2 outline filled by main block plus both wings with plausible inferred splits, no merged neighbour.
