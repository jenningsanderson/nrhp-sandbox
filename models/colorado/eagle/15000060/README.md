---
nrhp_ref: 15000060
name: Tigiwon Community House
state: colorado
county: eagle
city: Minturn
address: FSR 707, Holy Cross Dist., White River NF
gers_id: 7c753334-bb06-42e1-b1bb-71db66c41c6e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.420577175
lat: 39.523222075
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000060
sculpt: sculpt.py
anchor:
  lon: -106.420577175
  lat: 39.523222075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002248ef65ec9a5ac0936236b7f8c243403b095ba2e99a5ac070c09dfaf6c2434012e96d22e99a5ac004328518f9c2434040d763c7eb9a5ac0260230f9fac243402248ef65ec9a5ac0936236b7f8c24340
  bbox:
  - -106.4206786
  - 39.5231622
  - -106.4204794
  - 39.5232841
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000060 — Tigiwon Community House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text-only (Photos PDF not digitized).

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1933-34 one-story Rustic log meeting hall 48x24ft stone foundation, full-round saddle-notched log walls, side-gabled moderate roof cedar shingles overhung end gables, small gabled dormers both sides, massive 10ft-wide uncoursed stone chimney centered south wall, four triple-casement windows north+south, east/west casements with transoms, centered north batten door 6'10x4ft, east side door, 44ft-wide shed porch north with log columns/railing/8 concrete steps. Photos PDF not digitized.

## Match decision

Chosen GERS `7c753334-bb06-42e1-b1bb-71db66c41c6e` v1, score 90.0, dist 0.0 m,
area 123 m², sources Esri Community Maps. score90 point-in-footprint dist0 margin85; footprint 15.6x8.3m includes porch zone vs text hall 14.6x7.3m.
Anchor = footprint ring vertex-mean (-106.420577175, 39.523222075), never the NRHP point
(-106.42058132799997, 39.52325448100004).

## Model / stages / palette / heights

1 log hall side gable ridge along u; 2 north/south triple windows, end windows, doors; 3 north porch columns/rail/steps, south stone chimney, dormers. Palette brown logs, cedar roof.

Heights eave 3.2 m / total 5.4 m: Eave 3.2/total 5.4m inferred one-story log hall moderate gable; chimney 6.0m.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 15000060 Tigiwon Community House (eagle, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2/2.5/3.5/4 = 3.00
Verdict: HELD
Largest discrepancy: Text-only: log side-gable hall present but dormers are oversized/garbled, 44ft north porch and massive south stone chimney are barely legible, triple-casement rhythm sparse.
footprintProblem: none

Footprint point-in incl porch zone. Brown log/cedar palette plausible.
