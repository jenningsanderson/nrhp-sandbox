---
nrhp_ref: '77000932'
name: Tome Jail
state: new-mexico
county: valencia
city: Tome
address: Tome Plaza
gers_id: aecfc933-85e5-48ab-8474-e778145a2a0d
overture_version: 4
status: finished
held_reason: null
lon: -106.73101347
lat: 34.7402723
eave_height_m: 3.4
total_height_m: 3.82
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000932.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000932.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000932
sculpt: sculpt.py
anchor:
  lon: -106.73101347
  lat: 34.7402723
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006a2d7189c8ae5ac0d8857a55c25e414052e80654c9ae5ac0f0c74851c25e4140692ad54fc9ae5ac0a41ccc26c05e41404ccfaa85c8ae5ac08cdafd2ac05e41406a2d7189c8ae5ac0d8857a55c25e4140
  bbox:
  - -106.7310381
  - 34.740239
  - -106.7309889
  - 34.7403056
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000932 — Tome Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1875 Tome Jail: 15x25ft one-story flat-roofed stone room, SW corner of plaza, remnant of 50x25ft two-story adobe courthouse, 4ft black igneous rock walls with thin adobe plaster, dirt/lumber roof, two small barred windows south+west with sandstone sills/frames, sandstone door jambs/lintel with 1875 inscription, tandem doors. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `aecfc933-85e5-48ab-8474-e778145a2a0d` v4, score 13.9, dist 26.1 m,
area 32.6 m², name None, evidence [].
REASSIGNED/accepted nearest: 32.6m2 7.3x4.4m footprint dist26.1m matches documented 15x25ft (34.8m2) almost exactly; larger 105.9m2 neighbor and named Tome Gallery 289m rejected. Just over 25m threshold, size+plaza-corner evidence decisive.
Anchor = footprint ring vertex-mean (-106.73101347, 34.7402723), never the NRHP point
(-106.73086248699997, 34.74053384900003).
Footprint problem: none; courthouse remnant wall not in footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.32×4.42 m plan on footprint axes
   (u at -89.3°, front at +v), flat roof, eave 3.4 m / total 3.7 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: parapet, inscribed lintel panel.

Heights: Eave 3.4/total 3.7m one-story stone room from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Flat-roof stone box kept per Section 7 but openings rebuilt regular: tandem doors with sandstone jambs and 1875 lintel panel/bars, small barred windows (bars+sills) south/west/east, stone coursing bands, parapet cap; no broken door geometry.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Tandem doors rebuilt as solid box openings with sandstone jambs; 1875 lintel enlarged with taller digit bars; barred windows enlarged with five bars and bigger sandstone sills; wall darkened to black igneous rock, sandstone trim and dirt/lumber roof factors explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
