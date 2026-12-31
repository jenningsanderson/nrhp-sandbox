---
nrhp_ref: 99000667
name: Francestown Meetinghouse
state: new-hampshire
county: hillsborough
city: Francestown
address: Rte 136
gers_id: 168acdef-7681-4a0c-bd5c-156b625ce089
overture_version: 2
status: finished
lon: -71.81224251111111
lat: 42.98757324444445
eave_height_m: 7.6
total_height_m: 25.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000667.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000667.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000667
sculpt: sculpt.py
anchor:
  lon: -71.81224251111111
  lat: 42.98757324444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000d8a3cbf6fcf351c07c0c569c6a7e45407e9de5c3fdf351c017a3096f6a7e4540c061fdfafcf351c0df60b9ef627e454057ff31bef9f351c0f183f3a9637e4540aa42a8f7f9f351c055713ed0657e4540745a5c88faf351c08e017e326b7e45409d048074fbf351c0eddba4fd6a7e4540d9d7158efbf351c0b16197f26b7e45407396a311fdf351c03a8d599b6b7e4540d8a3cbf6fcf351c07c0c569c6a7e4540
  bbox:
  - -71.8123636
  - 42.9873943
  - -71.8121181
  - 42.9876693
publishable: true
held_reason: null
footprint_problem: too-big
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

# 99000667 — Francestown Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1801/03 meetinghouse rebuilt 1837 in Greek Revival style, 3x4 bay, approximately 48x78 ft with a 22x10 ft rear organ addition, two stories on a granite block foundation, white wood clapboards, front-gable asphalt-shingle roof, single brick chimney on the east front roof slope. Temple facade: cornice continuing across to form the pediment, three symmetrical sections divided by Ionic pilasters supporting a full entablature with dentiled cornice, three entrances with eight-panel doors, glass transoms and Ionic pilasters, 6/6 sash directly above each door, semi-elliptical fan centrally in the pediment. East and west elevations mirror each other with four large multi-light windows each (blind mid-portion where the balcony cuts through), molded surrounds with corner blocks. 1855 tower and spire in three parts: square clapboard base with flat cornerboards and the 1912 clock, dentiled projecting cornice, square belfry with round-arch openings flanked by pilasters with keystones and a balustrade in the lower arch, octagonal flushboard spire topped by a wood sphere and weathervane. Photo 1 (view SW, May 1998) viewed: pedimented south front, west side, dark shutters, clock faces, tall spire.

## Match decision

Chosen GERS `168acdef-7681-4a0c-bd5c-156b625ce089` v2, score 55.2, dist 1.9 m, area 437.7 m2, Overture name 'Old Meeting House', class church, sources OpenStreetMap + Microsoft ML Buildings. Confident: name/class convergence and the stepped outline decomposes exactly as documented — main block 16.3x25.7 m (u -8.9..7.39, v -18.65..7.06 at 8.7 degrees) plus a 7.6x3.3 m north rear projection matching the 22x10 ft organ addition, so the south end is the pedimented front and the tower rises behind it. Footprint is somewhat larger than the nomination's 48x78 ft; model is rooted in the footprint per program rule. No candidate rejected — top candidate is the building; next candidates are 48+ m away.
Anchor = footprint ring vertex-mean (-71.81224251111111, 42.98757324444445), never the NRHP point
(-71.81217480699996, 42.98739266000007).

## Model / stages / palette / heights

1. Massing: panelled two-story main block on footprint axes (u at 8.7 degrees, front south), front-gable roof (eave 7.6 m, ridge 11.4 m), rear organ addition with shed roof, three-part tower (clock stage, belfry) and octagonal spire.
2. Openings/features: three front doors with transoms, 6/6 sash above, pediment fan, four large windows on each mirrored side, rear addition and attic windows, clock discs on three faces, belfry round arches on all faces.
3. Refinement: granite foundation band, facade entablature and Ionic pilasters with capital blocks, door surrounds and steps, dark shutters, blind balcony bands on side windows, tower cornices, belfry balustrade, sphere and weathervane, brick chimney on east front slope.
Heights eave 7.6 m / ridge 11.4 m / total (vane) 25.1 m from two-story form and Photo 1 proportion; no Overture height used. Mapillary not used — NPS text/photos were sufficient. Awaiting independent judge; no judge scores claimed.

## Judge reviews

# Judge review — 99000667 Francestown Meetinghouse
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Octagonal spire is dark roof-coloured; make it white flushboard and colour the east-slope chimney brick.
footprintProblem: too-big
Temple front, front-gable roof, rear organ addition and three-part clock/belfry/spire tower match Photo 1 well.
Three doors with transoms, sash above, pediment fan and four large blind-banded side windows are correct and regular.
Ionic pilasters/entablature, shutters, clock discs, belfry arches/balustrade, sphere and weathervane all modelled.
Named church match with stepped outline, but footprint 16.3x25.7 m is larger than the documented 48x78 ft, hence too-big.
