---
nrhp_ref: '94001403'
name: Hurley, Arch, Conservancy District Office Building
state: new-mexico
county: quay
city: Tucumcari
address: 101 E. High St.
gers_id: 529a6074-ff2a-458b-b6d8-6b4931bd61f5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.72581342999999
lat: 35.17617481
eave_height_m: 4.4
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001403
sculpt: sculpt.py
anchor:
  lon: -103.72581342999999
  lat: 35.17617481
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000cf108e5976ee59c0c39904148f964140760d446076ee59c0f4cdeca98b9641401739550875ee59c0b91160a28b9641407758970975ee59c02a9f2f078b96414096f0df1772ee59c01e673ff78a96414037d19d1672ee59c00c10bba58b96414067ce9fdb70ee59c06513059f8b964140c0d1e9d470ee59c0fe55911b8f9641407156444d74ee59c0c9cc052e8f9641403cb6af4d74ee59c034df1c098f964140cf108e5976ee59c0c39904148f964140
  bbox:
  - -103.7259751
  - 35.1761159
  - -103.7256367
  - 35.1762445
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001403 — Hurley, Arch, Conservancy District Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Arch Hurley Conservancy District office, Spanish-Pueblo Revival, main rectangle 100 ft 4 in by 37 ft 1 in, 50 ft 9 in by 7 ft portal on peeled-log posts, tan cement stucco over concrete block, flat roof/simple parapet, grouped wood casement windows with hand-hewn lintels and concrete lug sills, later furnace room on north face.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 1: GERS `529a6074-ff2a-458b-b6d8-6b4931bd61f5` v2, score 28.0, dist 12.0 m, area 400.3 m², sources OpenStreetMap, Microsoft ML Buildings.

Dimension reassignment: candidate 1 is 30.6 m long, matching 100 ft 4 in main block plus portal; rejected nearer candidate 0, whose 24.0 m length cannot fit documented plan.

Anchor = primary footprint ring vertex-mean (-103.72581342999999, 35.17617481), never the NRHP point
(-103.72609112999999, 35.17626722500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 4.4 m / total 5.1 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Grouped casements/hand-hewn lintels sparse; flat roof reads sloped and furnace-room/portal subdivision merged.

Stage-5 changes: grouped casement windows in four groups with hand-hewn lintels and concrete lug sills; segmented flat roof cap with simple parapet; portal beam on thicker peeled-log posts with viga ends; furnace room door/window/chimney distinguished on north face; tan stucco. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Portal/furnace-room subdivision made legible within the merged footprint: portal beam and peeled-log posts enlarged, grouped casements given thicker hand-hewn lintels and lug sills with muntin grids, furnace room differentiated with its own parapet, door, window and chimney, canales enlarged. Closest to PASS; footprint fit remains the cap. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: portal/furnace room included in footprint. Interior beam/post construction not modelled externally.

## Judge reviews

None yet — awaiting independent judge.
