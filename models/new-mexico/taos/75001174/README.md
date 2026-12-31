---
nrhp_ref: '75001174'
name: Chapel of Santa Cruz
state: new-mexico
county: taos
city: Ojo Caliente
address: S side of Plaza off U.S. 285
gers_id: 53bd32d5-ee76-4b58-adb7-40161a7ea761
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.0465601
lat: 36.30311423
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001174
sculpt: sculpt.py
anchor:
  lon: -106.0465601
  lat: 36.30311423
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f73878cbfa825ac0d6f21483d126424056270c6ffb825ac07ec7f0d8cf264240159ada08fa825ac067b96c74ce264240c67df502fd825ac0ee597cafc6264240444651b1fb825ac05f01f15fc52642403474a213f8825ac0318c05cfce264240f73878cbfa825ac0d6f21483d1264240
  bbox:
  - -106.0466926
  - 36.3028984
  - -106.0463914
  - 36.3032688
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001174 — Chapel of Santa Cruz

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Chapel of Santa Cruz, Ojo Caliente (licensed 1811): adobe colonial chapel-fortress, facade with great sloping buttress right of door, corner protuberances hinting side towers, centre carried into low gable with square bell turret + wooden cross, later tin gable roof and cut windows, reduced to barn use. Photos viewed: facade with bell turret/cross and side elevation under tin roof.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `53bd32d5-ee76-4b58-adb7-40161a7ea761` v4, score 29.9, dist 10.1 m,
area 388.2 m², name None, evidence ['dist 10.1m'].
Top candidate score29.9 dist10.1m area388.2m2 (nearest <=25m, S side of plaza address) - provisional: footprint bbox c.27x41m is oversize/merged for a chapel and may include adjoining barn/plaza structures; no named church footprint nearby. Identity by proximity only.
Anchor = footprint ring vertex-mean (-106.0465601, 36.30311423), never the NRHP point
(-106.04668580099997, 36.30311279500006).
Footprint problem: oversize/merged footprint, chapel not separable.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.44×40.07 m plan on footprint axes
   (u at 339.5°, front at +v), gable_v roof, eave 5.2 m / total 8.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 5.2 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Compact chapel nave with tin gable stepped above lower south addition inside merged outline (low shell wall); sloping stepped buttress, corner protuberances, bell turret+cross on facade gable, cut windows on chapel walls. Remaining: merged footprint still oversize; chapel placement inferred.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Compact chapel made dominant with tin gable, tapered corner protuberances, larger stepped sloping buttress, arched facade door and enlarged cut windows proud on chapel walls, bigger bell turret/cross; merged south addition demoted low and set back and the outline reduced to a low wall; stucco with explicit baseColorFactor, tin-grey roof. Chapel placement within the oversize merged footprint is inferred, not documented fact. Remaining: merged footprint.
