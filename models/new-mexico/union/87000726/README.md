---
nrhp_ref: '87000726'
name: Folsom Hotel
state: new-mexico
county: union
city: Folsom
address: SW Jct. of Grand Ave. and Wall St.
gers_id: 5fbd04e9-8a72-4bd9-937d-adea92a70aa8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.91926699999999
lat: 36.84463905
eave_height_m: 7.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000726
sculpt: sculpt.py
anchor:
  lon: -103.91926699999999
  lat: 36.84463905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005e126745d4fa59c0fcd3fce71f6c42402195bd00d6fa59c09cf9d51c206c424003931b45d6fa59c0b1d8cb5b1a6c42404010c589d4fa59c010b3f2261a6c42405e126745d4fa59c0fcd3fce71f6c4240
  bbox:
  - -103.919328
  - 36.8445481
  - -103.919206
  - 36.84473
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000726 — Folsom Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Two-story rusticated sandstone hotel, 25x50 ft main block, flat roof, north front with three continuous arched storefront openings, center double doors/transom, two small arched second-floor windows, irregular side windows, rear frame and rock additions.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `5fbd04e9-8a72-4bd9-937d-adea92a70aa8` v1, score 41.9, dist 23.1 m, area 190.6 m², Overture name 'Folsom Hotel', sources OpenStreetMap.

Exact name Folsom Hotel, score 41.9; footprint is larger than main block because rear additions are included.

Anchor = primary footprint ring vertex-mean (-103.91926699999999, 36.84463905), never the NRHP point
(-103.91954968799996, 36.84466002900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 86° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 7.2 m / total 7.8 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Hip roofs on main/rear masses contradict flat-roof rusticated sandstone hotel; three arched storefront openings absent.

Stage-5 changes: hip/gable rear roof replaced by flat roofs with parapet; three enlarged arched storefront openings; smooth sandstone quoins, eyebrow hoods over two arched upper windows; sign letter bars; regular side/rear windows; rusticated sandstone. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: All three arched storefront openings rebuilt large with pale arch surrounds, recessed glass and center double doors with transom, sign band enlarged with letter bars, second-floor arched windows given eyebrow hoods and surrounds; rear additions differentiated lower with their own windows/door. Footprint includes rear additions (too-big). FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: rear additions included in footprint. Rear addition subdivision is approximate.

## Judge reviews

None yet — awaiting independent judge.
