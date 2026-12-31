---
nrhp_ref: '89000007'
name: John C. Vansant House
state: delaware
county: new_castle
city: Newark
address: 110 Possum Hollow Rd.
gers_id: 2fe84c1a-dc3c-4a65-9887-7770829c9218
overture_version: 2
status: finished
lon: -75.72698335
lat: 39.71396253333333
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000007
anchor:
  lon: -75.72698335
  lat: 39.71396253333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000043a5b67988ee52c0791f477364db4340d8648d7a88ee52c033654c6661db4340ebc4e57885ee52c00ae69e6461db434021657a7885ee52c08615b88663db434056a3b2bc86ee52c01ad58e8763db434056a3b2bc86ee52c0e45f707264db434043a5b67988ee52c0791f477364db4340
  bbox:
  - -75.72708
  - 39.7139097
  - -75.7268964
  - 39.714003
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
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

# 89000007 — John C. Vansant House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1810 two-story stone-and-frame double-pile side-hall dwelling, uncoursed fieldstone with larger quoining, stuccoed front/rear facades, frame weatherboard rear (north) facade, gable roof fiberglass shingles, moulded box cornice, interior gable-end chimney rebuilt brick above roof, symmetrical three-bay main facade side-hall entrance eastern bay, six-panel door four-light transom, 6/9 first-floor and 6/6 second-floor sash; c.1936 one-and-one-half-story stone/frame wing, three bays, Dutch door western bay, two gabled wall dormers on both facades with 6/6 sash, interior gable-end chimney, front/screened porch (Text Sec.7; Photo 1). Outbuildings not modelled.

MATCH: REASSIGNED: top candidate c29278a3 (score 90, point-in-footprint, 204.1m2, 24.6x8.2m rectangle east) is an agricultural outbuilding, not the L-plan house. Chosen candidate 1 named 'John C. VanSant House', score 23.9, 32.4m, 142.8m2 L-plan (deep main block west, shallower wing east) matching text/photo. Identity confident by name+plan; NRHP point evidently on outbuilding. Anchor unverified.

Chosen GERS 2fe84c1a-dc3c-4a65-9887-7770829c9218 v2, score 23.9, dist 32.4 m, area 142.8 m2, Overture height 6.8033766746521, name 'John C. VanSant House', evidence ["name-sim 0.65 'John C. VanSant House'"]. NRHP point [-75.72657970199998, 39.71413053900005] (never the anchor). Anchor = footprint ring vertex-mean (-75.72698335, 39.71396253333333), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.4 m. Eave 6.4/ridge 9.4m from Photo 1; Overture height 6.80m near eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Status held pending independent judge.

## Judge reviews

# Judge review — 89000007 (separate critical judge NJ29, did not sculpt)

Final scores: 4.0/3.0/3.5/3.0/4.0 = 3.5
Verdict: PASS
Largest discrepancy: On the wing facade the Dutch door and a first-floor window occupy the same western bay and overlap.
footprintProblem: none

Identity: confident by name plus L-plan. The point-in-footprint top candidate is an agricultural outbuilding and was rightly rejected; the chosen named footprint's deep main block and shallower wing match text and Photo 1.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): double-pile two-story main block with symmetrical three-bay side-hall facade, lower 1.5-story three-bay wing, two gabled wall dormers per wing facade, paired interior end chimneys and screened front porch are all present, and the main-block rhythm is regular. The wing door/window overlap is a regularity regression to fix, the screened porch is a solid black accent block rather than framed screening, the wing reads cream trim instead of stone with thick mortar, and chimneys take the dark accent rather than brick. Stucco-cream main walls are correct; passes at the bar.
