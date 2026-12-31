---
nrhp_ref: 82001693
name: Rockingham Hotel
state: new-hampshire
county: rockingham
city: Portsmouth
address: 401 State St.
gers_id: 668b6687-2f50-4390-99ea-5fb900e28119
overture_version: 1
status: held
lon: -70.759693373
lat: 43.075365855
eave_height_m: 17.5
total_height_m: 19.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001693.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001693.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001693
sculpt: sculpt.py
anchor:
  lon: -70.759693373
  lat: 43.075365855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000198ee733a0b051c0eac7cb3f9f89454058a76f3e9ab051c035f74663a3894540c8a1348a9bb051c0993a7e5ea78945403e810b0d9fb051c076b28aeda4894540a2d0b2ee9fb051c0b0d870a2a789454098d5e0229cb051c02088e244aa894540a4213e0b9db051c04ea4ea0dad894540e2cd7575a2b051c07444be4ba9894540723271aba0b051c00b02d0cda3894540bf28417fa1b051c04d0b033ba3894540198ee733a0b051c0eac7cb3f9f894540
  bbox:
  - -70.7599157
  - 43.0751724
  - -70.7594143
  - 43.0755937
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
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

# 82001693 — Rockingham Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Five-story brick hotel, 10-bay 105ft State St facade, symmetrical two 5-bay units each with central entrance, copper bay windows 3rd-4th floors, terra-cotta plaques, heavy cornice, attic story with two triangular pediments, striped rusticated basement, paired entrance columns/porticoes, ROCKINGHAM sign band. Two attached brick annexes to north/rear. Photo 1 viewed.

## Match decision

REJECTED top 31dfc305 point-in-footprint 607.9m2: that is a north annex block, not the 105ft facade. Chosen named 'Rockingham Hotel' 668b6687, 5 floors, south edge 32.7m = 105ft facade exactly, 877.2m2, dist 35.6m (NRHP point sits in annex). Confident by name+floors+facade length. Chosen GERS `668b6687-2f50-4390-99ea-5fb900e28119` v1, score 29.4,
dist 35.6 m, area 877.2 m².
Anchor = footprint ring vertex-mean (-70.759693373, 43.075365855), never the NRHP point
(-70.76006177399995, 43.075785524000025).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 25.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, shutters/sign band as documented; lettering not modelled.

Heights eave 17.5 m / total 19.6 m from nomination form, story count and
photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Facade rebuilt for legibility: front wall subdivided per bay x floor (no giant pale wall triangle), hard-burned red brick emitted as baseColorFactor with pale brick-course texture, verdigris-copper bays with dark-glass windows, striped rusticated basement bands with basement windows left visible, attic story blocks with proper triangular pediments and medallions over each entrance unit, wide sign band, stringcourses/cornice in trim. Judge 3/2/2/2/3=2.4 HELD, complex footprint (annexes retained, lower than main block).

## Judge reviews

# Judge review — 82001693 Rockingham Hotel
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: Fix the facade geometry/colour: full legible 10-bay red-brick front with striped rusticated basement, proper pediments and copper bays.
footprintProblem: complex
Five-story massing, two entrances, copper bay projections and annex blocks are present, and the 32.7m south edge equals the 105ft facade.
In render a giant pale triangular plane obscures much of the facade, so the symmetrical two 5-bay units do not read.
Pediments are token slabs, sign band is small/central, striped basement and terra-cotta/stringcourse detail are weak.
Brick renders pale tan, not hard-burned red brick; annex inclusion makes the footprint complex.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Blank red annex blocks dominate side/rear; pediments small, sign lettering absent, basement striping barely legible
footprintProblem: complex
Improvement vs prior 2.4: giant pale facade triangle gone; legible regular 10-bay front in hard-burned red brick, verdigris copper bays with dark glass, striped basement, attic pediments/medallions, wide sign band, stringcourses/cornice.
Two 5-bay units with central entrances/porticoes read symmetrically; no window-regularity regression vs stage 3.
Copper is bright teal and annexes are featureless, keeping materials/features at 3.
