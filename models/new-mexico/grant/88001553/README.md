---
nrhp_ref: '88001553'
name: Fleming Hall
state: new-mexico
county: grant
city: Silver City
address: 10th St. NE of Bowden Hall, WNMU
gers_id: eecaa2e2-1257-47cb-950e-1de70a572497
overture_version: 4
status: finished
held_reason: null
lon: -108.28247319
lat: 32.77699385
eave_height_m: 7.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001553
sculpt: sculpt.py
anchor:
  lon: -108.28247319
  lat: 32.77699385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000c59a801516125bc005696be9766340407de882fa16125bc05e3ea3be766340409bea24b616125bc0679df17d71634040ef33d36215125bc09c548f8f7163404078bbb95315125bc079e008f76f634040b41ebe4c14125bc067d13b157063404050d2b2a412125bc0f6b9354470634040142d2faf12125bc00d9aa78471634040796869b812125bc0b47cb83f72634040d9e9077511125bc0486aa164726340400369b57611125bc0dd578a897263404062cd12ae11125bc034a5507177634040f78ce9ae11125bc0521a20877763404002918f2713125bc0bd2c3762776340407fc6e0bc13125bc00af8904b77634040ea1d13ce13125bc09f550b917863404060a7fd7b15125bc0e0ba62467863404084f3a96315125bc0f3599e0777634040c59a801516125bc005696be976634040
  bbox:
  - -108.2826525
  - 32.7768544
  - -108.2823155
  - 32.7771169
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001553 — Fleming Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 two-story painted brick California Mission Revival + basement, T-shaped, two hipped roofs asbestos shingles round tile seams exposed rafters, 1/1 double-hung square lower / round-top segmental-arch upper, continuous brick sills, recessed brick panels, raised brick entrance single door sidelites/transom. Photo south facade viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `eecaa2e2-1257-47cb-950e-1de70a572497` v4, score 115.0, dist 0.0 m,
area 665.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name Fleming Hall.
Exact name point-in-footprint score 115; T plan approximated main + rear wing.
Anchor = footprint ring vertex-mean (-108.28247319, 32.77699385), never the NRHP point
(-108.28246451299998, 32.77688432200006).
Footprint problem: T-plan approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28×22 m main block on footprint axes
   (u at 180°, front at +v), roof hip, plus documented wings where present.
2. Openings/features: 7 front bays, 5 side bays, 2 floor(s), arch openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 7.6 m / total 9.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Lower windows changed arched->square (upper remain round-top arch); continuous sills and recessed panels added; T rear wing given two floors of openings on end and sides.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.
