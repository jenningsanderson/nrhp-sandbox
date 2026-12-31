---
nrhp_ref: '87001517'
name: Cornucopia
state: delaware
county: new_castle
city: Middletown
address: CR 433, Bethel Rd.
gers_id: 6d2285f0-d7eb-4ee3-9723-1ce7c8f83a48
overture_version: 2
status: finished
lon: -75.77314836000001
lat: 39.525741599999996
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001517
anchor:
  lon: -75.77314836000001
  lat: 39.525741599999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a337818e7bf152c06ffb79ae4ac34340d287d3ee7cf152c0041dad6a49c343400eebd7e77bf152c082305cc246c34340b0bd608179f152c0c9d6e9f648c34340bcad99217af152c0924726964ac34340ce1b278579f152c092ff6e264bc34340fcdea63f7bf152c02b847a9f4fc343409789c7ea7bf152c0ded2c5014fc3434085c2b1787bf152c037667eda4dc34340088728707cf152c0a99729f74cc34340a337818e7bf152c06ffb79ae4ac34340
  bbox:
  - -75.7732503
  - 39.5255969
  - -75.7730411
  - 39.5258674
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001517 — Cornucopia

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1845 subdued Greek Revival two-and-one-half-story L-plan frame dwelling, gable roof with green asphalt shingles, three segmental-arched dormers each slope, two rectangular brick chimneys enclosed in gable ends, beaded verge/moulded box cornice, white weatherboard covered with brick-impressed asphalt sheet, granite foundation, five-bay facade center entrance, 6/6 sash, eight-panel door with flat transom/six-light fan, one-and-one-half-story service wing extending northwest off rear with single-pitch flounder roof in two sections (Text Sec.7; Photos 1-4 house, rest farm buildings not modelled). Full-width porch in Photo 1 modelled.

MATCH: Top candidate chosen: exact name, point-in-footprint, score 145.0, 0.0m, 278.4m2 L-plan; identity confident. Footprint merges porch/wing irregularly; split inferred. Anchor unverified.

Chosen GERS 6d2285f0-d7eb-4ee3-9723-1ce7c8f83a48 v2, score 145.0, dist 0.0 m, area 278.4 m2, Overture height 6.427705764770508, name 'Cornucopia', evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 1.00 'Cornucopia'"]. NRHP point [-75.77313428705406, 39.52580580397891] (never the anchor). Anchor = footprint ring vertex-mean (-75.77314836000001, 39.525741599999996), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.6 m, total 10.2 m. Eave 6.6/ridge 10.2m from 2.5-story Photo 1; Overture height 6.43m near eave, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Status held pending independent judge.

## Judge reviews

# Judge review — 87001517 (separate critical judge NJ29, did not sculpt)

Final scores: 3.0/4.0/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: The northwest service wing is too tall and long with an over-steep flounder roof plane, reading as a second barn-like block behind the main house (Photos 1-2).
footprintProblem: merged

Identity: confident. Exact name, NRHP point inside the L-plan footprint, score 145; the footprint irregularly merges porch and service wing, so the internal split is inferred.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): the 2.5-story five-bay main block is right — center entrance, regular 6/6 rhythm with no overlaps, three dormers per slope, paired gable-end chimneys, full-width tetra-style porch on posts, green shingle roof. Dormers are gabled rather than segmental-arched and the brown clapboard palette only approximates white weatherboard under brick-impressed asphalt sheet, though it matches the dark Photo 1/2 walls. The wing's massing is the weak category and keeps this at the pass bar; fix the wing height/roof pitch before any other refinement.
