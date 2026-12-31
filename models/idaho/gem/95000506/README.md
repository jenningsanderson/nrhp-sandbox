---
nrhp_ref: '95000506'
name: Oregon Short Line Railway Depot
state: idaho
county: gem
city: Emmett
address: 119 N. Commercial Ave.
gers_id: e7417a59-9c65-4b5b-a207-e8ab98cbab02
overture_version: 2
status: finished
held_reason: null
lon: -116.501407225
lat: 43.87639785
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000506
sculpt: sculpt.py
anchor:
  lon: -116.501407225
  lat: 43.87639785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000610cf67013205dc0f4cb16ff2df0454049c78b3b14205dc0cf17d6e830f04540a51309a61a205dc0e304018d2df045401673c6e619205dc0202922c32af04540610cf67013205dc0f4cb16ff2df04540
  bbox:
  - -116.5016265
  - 43.876305
  - -116.5011866
  - 43.8764926
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 95000506 — Oregon Short Line Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1924 one-story combination depot approx 108x26.5ft, rectangular one bay wide by four bays long (restrooms/lounges, waiting room, ticket office, express/baggage, freight), eastern freight room 36.5x24.5ft retained from 1902 depot raised 4ft with large cross-brace sliding loading doors and bracketed boxed cornice, balloon frame shiplap on concrete, moderate-pitch hipped cedar-shingle roof, waiting-room bay outset north and south with paired glass/panel doors, five-light transom, round-arched pressed-tin hood on ornate brackets, paired 9/9 sash near entrance, sill beltcourse except freight, west double/triple 9-light casements, boxed cornice wide overhangs, two gable-end brick chimneys. Photo south facade viewed.

## Match decision

Chosen named 'Thunder Mountain Line' e7417a59 point-in-footprint (true dist 0.0m recomputed), area 345.1m2, rotated long axis ~20deg matching 108ft depot; no competing candidate within 32m. Original score/distM not trusted (offset bug).
Chosen GERS `e7417a59-9c65-4b5b-a207-e8ab98cbab02` v2, true dist 0.0 m, area 345.1 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.501407225, 43.87639785), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.7×10.7 m u/v bounds (u at 20°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 4.4 m / total 7.2 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.88, 0.84, 0.74, 1], roof [0.36, 0.32, 0.29, 1], accent [0.4, 0.38, 0.34, 1], texture clapboard.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

## Judge reviews

# Judge — 95000506 Oregon Short Line Railway Depot (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Freight sliding doors/bracketed cornice and waiting-room bay hoods are simplified; sash regularity is imperfect
footprintProblem: none

Photo/text: long one-story hipped depot ~108x26.5 ft, outset waiting bay, raised eastern freight room, two chimneys. Model (345.1 m2, point-in, named) captures long hip mass, bay, freight doors, brackets and chimneys recognizably.
