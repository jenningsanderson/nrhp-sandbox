---
nrhp_ref: '90000141'
name: US Post Office--Truth or Consequences Main
state: new-mexico
county: sierra
city: Truth or Consequences
address: 400 Main St.
gers_id: 61458dc6-1dda-4c09-9bb2-2ad1c984fec6
overture_version: 2
status: finished
held_reason: null
lon: -107.25331149
lat: 33.12978701
eave_height_m: 5.6
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000141
sculpt: sculpt.py
anchor:
  lon: -107.25331149
  lat: 33.12978701
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004f26c9ce36d05ac0ef3614e3a1904040c6f76aec37d05ac07afeb4519d90404031df0bdd36d05ac0fd9a51989c904040795dbf6037d05ac093a8177c9a9040402634ee7236d05ac034ba83d89990404085b2f0f535d05ac0457b61d79b904040bbf9fce634d05ac0c817fe1d9b904040d4cb39c233d05ac002c2e2cb9f9040404f26c9ce36d05ac0ef3614e3a1904040
  bbox:
  - -107.2534133
  - 33.129695
  - -107.2531591
  - 33.1299404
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

# 90000141 — US Post Office--Truth or Consequences Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

One-story poured-concrete Classical Revival post office on raised basement, flat roof, symmetrical north facade: 5 flat-arched bays, centered entry with double doors/transom, 2 window bays each side, pilasters, belt course, bas-relief panels, incised lettering panel, 6 steps with square buttresses + ramp; E/W facades 4 bays, rear loading platform, square chimney SW corner. Photos 1-3 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `61458dc6-1dda-4c09-9bb2-2ad1c984fec6` v2, score 90.0, dist 0.0 m,
area 355.4 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in-footprint score90 at 400 Main St.
Anchor = footprint ring vertex-mean (-107.25331149, 33.12978701), never the NRHP point
(-107.25332917899999, 33.12983635000006).
Footprint problem: none; rear platform within prism.

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.46×18.94 m plan on footprint axes
   (u at 68.4°, front at +v), flat roof, eave 5.6 m / total 6.1 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: belt course, inscription panel, chimney, steps, ramp.

Heights: Eave 5.6/total 6.1m parapet, raised-basement one-story from photos; Overture height 6.18m consistent. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Dark pitched hip deleted: flat roof + parapet on main block and west wing; symmetrical 5-bay north facade (4 flat-arch windows + centered raised door, 6 steps with buttresses), pilasters, belt course, lettering panel with letter bars, raised basement, rear platform/chimney.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Pilasters widened with capitals/bases; lettering panel enlarged with taller incised bars; bas-relief panels over the bays and parapet cap added; flat-arch windows as box openings; basement band tightened (no zigzag); concrete trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
