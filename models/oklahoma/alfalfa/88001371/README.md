---
nrhp_ref: "88001371"
name: Cherokee Armory
state: oklahoma
county: alfalfa
city: Cherokee
address: Second and Kansas Sts.
gers_id: 55c5ec62-03f1-4a30-841b-8dc2ab94553b
overture_version: 4
status: held
held_reason: "stage-5 fix awaiting re-judge; identity_held merged duplicate GERS, south sub-block inferred; nearest rejected"
lon: -98.35663781
lat: 36.75622238
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001371
sculpt: sculpt.py
anchor:
  lon: -98.35663781
  lat: 36.75622238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b00000001bd152ed09658c0e609df56d56042403c79a235d09658c04f3860fcd96042409d4e0d8fd89658c00e49d2dad96042407ff0468bd89658c00f3b9d75d76042400e21f829d89658c038ba4a77d7604240804f070dd89658c0cb411a5fc5604240f1aec44dd79658c089809e61c56042409eb0694ad79658c05517f032c360424027c8be1ad69658c0d294f837c3604240ec0b3213d69658c0699489b6be604240a1979bb9d19658c09e4b27c8be6042409576b4bbd19658c09ee9ca0cc0604240e9071ad8cf9658c0d9a55714c060424084e3e8e0cf9658c042e84592c5604240ee62f5a2d19658c09beb8f8bc5604240416150a6d19658c0cf543ebac7604240668286a3d09658c0b81270bec7604240b980e1a6d09658c022d797b6c9604240c5e97f14d09658c0e0151cb9c96042401e04d31fd09658c07d0970d5d0604240955faba9d19658c06bcc90cfd0604240f47eedaad19658c06b0e10ccd16042405efef96cd39658c02f5283c4d160424052dd126fd39658c02fc214e5d2604240e85d06add19658c0d6becaebd260424006bcccb0d19658c0d4ccff50d560424001bd152ed09658c0e609df56d5604240
  bbox:
  - -98.3569677
  - 36.7558201
  - -98.3564358
  - 36.7566524
---

# 88001371 — Cherokee Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1936 WPA red-brick armory rectangular 141x126ft, central two-story portion single-story side segments, flat roof concrete parapet moldings, four garage doors in archways north flanking recessed arched entry, elongated metal casement windows singly spaced both stories, stepped pilasters white stone moldings, gabled drill-hall end in photo. Photos 1-2 viewed.

## Match decision

Chosen GERS `55c5ec62-03f1-4a30-841b-8dc2ab94553b` v4, score 5.7, dist 34.3 m,
area 3546.2 m², sources Microsoft ML Buildings. identity_held merged duplicate GERS with Cherokee IOOF 219: nearest 229m2 candidate rejected (far smaller than 43x38m armory); armory modelled 43x38m at south sub-block of 3546m2 merged block (size convergence), placement inferred.
Anchor = footprint ring vertex-mean (-98.35663781, 36.75622238), never the NRHP point
(-98.35606758499995, 36.75633512400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 7.6 m / total 8.4 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 2.5/2.5/2.5/3/2 = 2.50; Verdict: HELD.
Largest discrepancy: merged duplicate-GERS block, south sub-block inferred; model reads squat/flat, four arched garage doors and recessed entry absent in render, drill-hall gable a dark wedge.
Fix: Four arched garage doors enlarged with stone lintel bands, recessed arched entry framed/projected with entablature, elongated casements both stories, drill-hall gable arched windows both ends, parapet/string bands thickened, plaque enlarged; pilaster caps no longer float over one-story side segments (stage-3 loop corrected). Merged duplicate-GERS south sub-block unchanged/inferred.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.
