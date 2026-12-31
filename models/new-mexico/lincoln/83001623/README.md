---
nrhp_ref: '83001623'
name: Jicarilla Schoolhouse
state: new-mexico
county: lincoln
city: Jicarilla
address: NM 349, Lincoln National Forest
gers_id: 6b42dce2-a11a-4da7-ad31-80ad174d7c82
overture_version: 4
status: finished
held_reason: null
lon: -105.654854
lat: 33.861175
eave_height_m: 3.1
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001623
sculpt: sculpt.py
anchor:
  lon: -105.654854
  lat: 33.861175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000569c6a2e9695ac01230babc39ee4040ca6aba9ee8695ac01230babc39ee4040ca6aba9ee8695ac0edf1423a3cee40400569c6a2e9695ac0edf1423a3cee40400569c6a2e9695ac01230babc39ee4040
  bbox:
  - -105.654885
  - 33.861137
  - -105.654823
  - 33.861213
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001623 — Jicarilla Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1907 one-room squared-log schoolhouse 16x30ft, gabled ends with vertical board-and-batten and a large window in each gable, corrugated metal roof, large central front entrance (pair of panelled doors, south facade), small rear entrance offset, three large 2/2 windows each side, plain milled plank trim, rock foundation, central stovepipe. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `6b42dce2-a11a-4da7-ad31-80ad174d7c82` v4, score 36.6, dist 3.4 m,
area 48.1 m², name None, evidence ['dist 3.4m'].
Score36.6 dist3.4, only candidate; 8.4x5.7m footprint close to documented 9.1x4.9m.
Anchor = footprint ring vertex-mean (-105.654854, 33.861175), never the NRHP point
(-105.65491498499995, 33.86122999000003).
Footprint problem: ML footprint slightly wider/shorter than documented 30x16ft.

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.4×5.74 m plan on footprint axes
   (u at 90.0°, front at -u), gable_u roof, eave 3.1 m / total 5.0 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: rock foundation band, stovepipe, entry step.

Heights: Eave 3.1/total 5.0m from photos (tall gable). Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Log construction legible: dark log wall factor (0.34/0.22/0.14) with pale chinking bands every 0.45m, board-and-batten gable ends (trim triangles + batten strips), three large regular 2/2 each side, large gable windows, rock foundation, stovepipe.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Window/door trim rebuilt as solid box openings (no diagonal deformation); gable battens now follow the roof slope in plank trim; corner boards and eave trim added; log/chinking/trim factors explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
