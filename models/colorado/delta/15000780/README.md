---
nrhp_ref: 15000780
name: Bross Hotel
state: colorado
county: delta
city: Paonia
address: 312 Onarga Ave.
gers_id: 489d2a00-9623-4dc8-9057-86ac90d80144
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.59691791666667
lat: 38.86886688333333
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000780.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000780.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000780
sculpt: sculpt.py
anchor:
  lon: -107.59691791666667
  lat: 38.86886688333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009918816731e65ac089f08a3b396f43408c3045b934e65ac00740811c396f434062c8a0c934e65ac060e7a6cd386f4340560042da35e65ac0906b43c5386f4340de9e31dd35e65ac0def41db2376f43409709754735e65ac05aa038db376f43407478ad2935e65ac073446392366f434092f0187934e65ac04436902e366f4340bb9dd89e34e65ac0d324c2d0346f434057827b5432e65ac0a3a025d9346f43408896862b31e65ac0805479f1346f43408896862b31e65ac09149a187356f43409918816731e65ac089f08a3b396f4340
  bbox:
  - -107.5970376
  - 38.8687993
  - -107.5967511
  - 38.8689341
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000780 — Bross Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read (58pp photos embedded; Photos 1p))

Two-and-a-half-story Late Victorian brick hotel about 30×50 ft, triple-brick, cut sandstone foundation, modest gambrel roof fishscale gable ends. Two-story full-width east front porch about 30×10 ft, five wood columns first story, five turned spindles second, centred second-floor porch door, two segmental-arch windows each side. Main door slightly off-centre with transom, segmental-arch one-over-one windows rough-faced stone sills.

## Match decision

Point-in + name Bross Hotel Bed & Breakfast score 105.3. Outline complex; text plan + porch (18.4×9.1 m) modelled inside.
Chosen GERS `489d2a00-9623-4dc8-9057-86ac90d80144` v1, score 105.3, dist 0.0 m,
area 296 m², sources OpenStreetMap, Overture height None.
Anchor = footprint ring vertex-mean (-107.59691791666667, 38.86886688333333), never the NRHP point [-107.59681648499998, 38.86887424200006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.4×9.1 m block (u at 1.3°, front E), gambrel-approximated steep gable hotel block.
2. Openings/features: segmental-arch windows, porch doors.
3. Refinement: two-story porch columns/rails, sign board.

Heights eave 6.4 m / total 10.2 m — Eave 6.4m/total 10.2m 2.5-story gambrel; no Overture height.
Gaps/inference: Gambrel profile approximated; 1912 addition not separate. Mapillary not used.

## Judge reviews

# Independent judge — delta/15000780

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Gambrel roof approximated as steep gable, losing fishscale gambrel profile; porch columns/rails sparse.
footprintProblem: complex outline; text dims+porch modelled
Pass bar: mean>=3.5, no category<3, footprint>=3.
