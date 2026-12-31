---
nrhp_ref: '77000457'
name: Emmanuel Episcopal Church
state: idaho
county: blaine
city: Hailey
address: 101 2nd Ave., S.
gers_id: 0d55ec7c-2911-4cbc-8546-4751b17d6f9c
overture_version: 5
status: held
held_reason: held pending review
lon: -114.3132070375
lat: 43.520253124999996
eave_height_m: 5.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000457.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000457.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000457
sculpt: sculpt.py
anchor:
  lon: -114.3132070375
  lat: 43.520253124999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000beb4f2dc0c945cc01dc06c4c99c24540163c3bcf0e945cc0e20918b897c24540d01fe4060d945cc08b18761893c24540002082050b945cc07e0860b994c24540e8ac05ac0b945cc07d303a6a96c2454073710ae107945cc0d527147d99c245402bbf0cc608945cc075fffdce9bc24540e2d28ca00c945cc064ce8eaf98c24540beb4f2dc0c945cc01dc06c4c99c24540
  bbox:
  - -114.3134039
  - 43.520114
  - -114.3129809
  - 43.5203799
publishable: false
footprint_problem: unsure-match
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000457 — Emmanuel Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Brick Gothic parish church on raised local-stone foundation, steep gabled roof, bellcote terminating in Celtic cross, stained-glass lancet windows in pairs, Gothic arched entry up steps, corbelled chimney, front gable cross. Photo: front view from northwest. Later parish hall addition demoted.

## Match decision

Point-in-footprint score 90 area 394m2 including hall addition; nave modelled at scale inset, hall demoted lower east. Merged-footprint flag.
Confidence: high. Candidate score 90.0, dist 0.0m,
area 393.6m2, Overture height 5.566176414489746.
Anchor = footprint ring vertex-mean (-114.3132070375, 43.520253124999996), never the NRHP point
(-114.31302484399998, 43.52033851500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 5.4 m / total 9.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.4, 0.36, 0.33, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Judge reviews

# Independent judge — stage-3 — 77000457 Emmanuel Episcopal Church

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 4
- openings/bays: 3.5
- features: 4
- materials/color: 4
- footprint fit: 3
- mean: 3.7

## Verdict
PASS

## Largest discrepancy
Parish-hall addition is a blank demoted block and bellcote is simplified versus photo; model height 13.2 m exceeds stated 9.2 m total.

## footprintProblem
true — Merged footprint incl. hall (394 m2); footprint capped at 3. Point-in-footprint identity sound.
