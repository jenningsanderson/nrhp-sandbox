---
nrhp_ref: 88000177
name: Hubbard, Thomas Russell, House
state: new-hampshire
county: hillsborough
city: Manchester
address: 220 Myrtle St.
gers_id: e59f2492-08b9-4a23-8a90-41ec4d1b643f
overture_version: 2
status: finished
held_reason: null
lon: -71.45458285625
lat: 42.99837431875
eave_height_m: 8.6
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000177
sculpt: sculpt.py
anchor:
  lon: -71.45458285625
  lat: 42.99837431875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000c569d2b716dd51c0cd429660cc7f4540e8fa99d516dd51c061a010a6cd7f4540c4a8b57a18dd51c06749db53cd7f45404714a46318dd51c0d3478556cc7f45403a9160aa19dd51c0a367c416cc7f45400bdfb18e19dd51c0c23ef0e7ca7f45401c61acca19dd51c09ec431dcca7f45402338899c19dd51c00a815ce2c87f45402383dc4518dd51c08d5f7825c97f454035a9b23918dd51c0dba09ba2c87f4540ac3b719417dd51c0f3107cc2c87f4540c47d3f9017dd51c0cf68ab92c87f4540a193ef6316dd51c081cb63cdc87f4540cb40af8916dd51c0f83d4569ca7f454042469b3e16dd51c0f723a01dcb7f45404e7e8b4e16dd51c07a8cf2cccb7f4540c569d2b716dd51c0cd429660cc7f4540
  bbox:
  - -71.4546992
  - 42.9983085
  - -71.4544827
  - 42.9984634
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000177 — Hubbard, Thomas Russell, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: assumptive match: nearest house footprint 17.0m, L-plan complex outline; identity_held. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1867 Thomas Russell Hubbard House, Italian Villa, 2.5-story beaded-clapboard frame on split-fieldstone foundation, L-plan disguised by intersecting roofs, porches/bays/balconies/canopies, flat-roofed L core, dominant 4-story hip-roofed tower at axis intersection marking entrance (flat portico on paired square columns, bracketed/denticulated entablature; tower 2nd pedimented window, 3rd bulls-eye, 4th three arched windows/elevation, rope moulding, console brackets, deep cornice); east wing 3-sided bay + balustraded balcony + canopy + arched attic window, 2-story bay on east; west wing canopy, arched window, end bay/balcony. Photo 1 south front viewed.

## Match decision

Chosen e59f2492 218.2m2 dist17.0m score23.0, class house 3 floors, L/complex outline 17.6x17.1m matching tower+wings; rejected 3460c453 37m2 garage and smaller fragments. Assumptive nearest <=25m, identity_held. Identity: assumptive. Score 23.0, dist 17.0 m,
area 218.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.45458285625, 42.99837431875), never the NRHP point
(-71.45428197899997, 42.99833651900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted volumes and roof/tower forms per nomination (u at 7.6°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/dormers/steps as documented; lettering not modelled.
4. Judge gate: 3/3/4/3/3 = 3.2, HELD. Largest discrepancy: tower an 8.5 m-deep slab fin instead of a square shaft.
5. Fix round: tower rebuilt as a square 3.2x3.2 m shaft (finial re-centred, side bulls-eyes + triple arched 4th-story windows added) over a lower flat-roofed L core; main block truncated hip replaced by flat roof; east bay rebuilt three-sided/angled with sash on the angled faces; split-fieldstone foundation bands on all wings. Saved as `rounds/stage-5.gltf`; awaiting re-judge (JUDGE.md untouched).

Heights eave 8.6 m / total 15.0 m. Eave 8.6m main/total 15.0m tower hip (finial 15.9m), 4-story tower vs 2.5-story house from photo.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 88000177 Hubbard, Thomas Russell, House
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 3/3/4/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Make the tower a square ~3.2x3.2 m shaft; it is currently an 8.5 m-deep slab fin through the house.
footprintProblem: unsure-match

Tower entrance portico on paired columns, pedimented second window, bulls-eye third, three arched fourth-story windows, deep cornice and finial match the Italian Villa description/photo.
East balcony/canopy, west canopy and intersecting wing gables are present with regular openings.
But the dominant tower massing is wrong in depth, the flat-roofed L core is a truncated hip, and the three-sided east bay is a flat wall; fieldstone foundation is a plain accent band.
Identity assumptive (17.0 m, score 23.0, L outline), so footprint fit capped at 3.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Split-fieldstone foundation is still a plain accent band and identity remains assumptive, capping footprint fit at 3.
footprintProblem: unsure-match
Tower rebuilt as a square 3.2x3.2 m shaft with centred finial, side bulls-eyes and triple arched fourth-story windows; flat-roofed L core replaces the truncated hip.
Three-sided east bay with sash on angled faces fixes the flat wall; no regression vs stage 3, improvement from prior mean 3.2.
