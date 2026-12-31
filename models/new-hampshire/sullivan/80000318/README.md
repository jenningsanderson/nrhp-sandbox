---
nrhp_ref: 80000318
name: English Church
state: new-hampshire
county: sullivan
city: Claremont
address: Old Church Rd.
gers_id: 1f5a7a62-e6f3-4421-81d3-5b8f5a8f0b79
overture_version: 2
status: finished
held_reason: null
lon: -72.371367887
lat: 43.38375325
eave_height_m: 6.6
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000318
sculpt: sculpt.py
anchor:
  lon: -72.371367887
  lat: 43.38375325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a9f00cbfc01752c07a9ff4cf1db14540b59b2a29c11752c0b90c497721b1454089aeb085c51752c04352b06b20b145409bbd7d67c51752c0a3186a5e1fb145406b4d4e48c61752c06d33ba281fb14540eea1331fc61752c044e856be1db145405afc016ac51752c080d2f5e91db14540834d9d47c51752c009ea4aba1cb14540a9f00cbfc01752c07a9ff4cf1db14540
  bbox:
  - -72.3714772
  - 43.3836892
  - -72.3711393
  - 43.3838338
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000318 — English Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: confident (score>=34, documented common-name match).

## Evidence (Section 7 read; Photos PDF viewed)

Union (English) Church: rectangular frame gable-roof church, six arched windows each side, square tower on west end rising above ridge, arched tower windows at three levels, octagonal open belfry with heavy cornice, lattice balustrade, elongated pyramidal corner turrets, octagonal wooden ogee dome with tall mast/spire, eight posts with curved frieze boards, clapboarded white; extended 25ft 1820, chimney at east end in photo. Photos west facade and southern elevation viewed.

## Match decision

Chosen 1f5a7a62 'Union Church' score42.3 with margin (name is documented common name of English Church), 295.8m2; footprint tower notch west + long body matches nomination exactly. REJECTED f938610b Old St Mary's Catholic Church and nearer unnamed fragments. Confident.
Chosen GERS `1f5a7a62-e6f3-4421-81d3-5b8f5a8f0b79` v2, score 42.3, dist 56.8 m, area 295.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.371367887, 43.38375325), never the NRHP point (-72.37127107099997, 43.38318574400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 9°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 6.6 m / total 19.5 m. Eave 6.6m/ridge 10.4m/tower 13.4m/dome+mast 19.5m from photo proportions (tower above ridge, belfry/dome/mast).
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.

## Judge reviews

# Judge review — 80000318 English Church
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Refine the ogee dome profile (cone approximation) and lattice balustrade at the belfry deck.
footprintProblem: none

West square tower above ridge, octagonal open belfry on eight posts, corner turret pyramids, dome cone with mast and six arched windows per side match nomination/photos.
Tower arched windows at three levels and east stained window present; bay rhythm regular.
White clapboard and grey roof correct; curved frieze boards/balustrade simplified.
Named 'Union Church' footprint with tower notch is a confident match.
