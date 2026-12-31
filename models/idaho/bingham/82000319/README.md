---
nrhp_ref: '82000319'
name: Jones, J. W., Building
state: idaho
county: bingham
city: Blackfoot
address: 104 Main St., NE
gers_id: bfbc164f-1aba-4aa6-a2c6-36765b7443dc
overture_version: 2
status: held
held_reason: awaiting independent judge
lon: -112.345059360
lat: 43.189339907
eave_height_m: 4.4
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000319
sculpt: sculpt.py
anchor:
  lon: -112.345059360
  lat: 43.189339907
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000004ebdc9ca0a165cc0afc1b11d429845405c55f65d11165cc04b6d4eca49984540734c71b012165cc0f960be6147984540b689eeb410165cc05a89d40f459845407a54fcdf11165cc09c983ff04298454091065cfc12165cc001721d3e4498454006e3964517165cc0db10887c3c9845402f489ffb17165cc0b1a547533d98454004920b291a165cc0c5da29673998454053ab54f517165cc025a71bcd36984540be47a23c18165cc0c6e6994d369845402e56d4601a165cc018213cda3898454068db7a971c165cc033a3c453349845404803d3c416165cc066b50aac2d98454084c2fb0516165cc054782ba62d9845404ebdc9ca0a165cc0afc1b11d42984540
  bbox: [-112.3454951, 43.1888931, -112.3444087, 43.1897519]
footprint_problem: merged
---

# 82000319 — Jones, J. W., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

J.W. Jones Building 1913: diminutive one-story red brick, stone trim, 50ft Main St frontage extending 70ft back along Pacific, facade ABAABA (two single doors separated/flanked by four identical lights), transomed openings double door width, flat arches of diagonally set bricks with key/side stones, outset header course, bold stone cornice below stone coping at flat roof, segmental-arch rear fenestration, small concrete-block rear addition. Photo from east: corner brick block, white-trimmed flat-arch openings, cornice. Modelled at documented scale inset in merged block near point.

## Match decision

Top candidate score 90 point-in shared merged block bfbc164f (3411.9m2), also claimed by Standrod Bank/I.O.O.F. Hall (and erroneously Ross Fork Church, skipped) — grouping noted, footprint_problem merged.
Match confidence: medium (point-in merged block). Chosen GERS bfbc164f-1aba-4aa6-a2c6-36765b7443dc v2, score 90.0, dist 0.0m, area 3411.9m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.345059360, 43.189339907), never the NRHP point [-112.34464371299998, 43.189504216000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2x21.3 m model on footprint axes (u at 51.1°, centre offset 35.3,-14.8 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.4 m / total 5.1 m from nomination form, documented dimensions and photo proportion.
Wall [0.55, 0.28, 0.2, 1], roof [0.45, 0.45, 0.46, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. ABAABA transomed facade, flat brick arches/keystones, stone cornice/coping, red brick, rear concrete addition; merged inset cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Merged-inset ABAABA facade legible: lights/doors full bay width, piers between all six bays, continuous transom bar, larger flat arches/keystones, deeper stone cornice; side fenestration completed. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.
