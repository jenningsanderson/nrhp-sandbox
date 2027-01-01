---
nrhp_ref: '84002953'
name: Cherokee IOOF Lodge No. 219
state: oklahoma
county: alfalfa
city: Cherokee
address: Grand Ave. and 2nd St.
gers_id: 55c5ec62-03f1-4a30-841b-8dc2ab94553b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix awaiting re-judge; identity_held merged duplicate
  GERS, NE sub-block inferred
lon: -98.35663781
lat: 36.75622238
eave_height_m: 7.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002953.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002953.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002953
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
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix awaiting re-judge; identity_held merged duplicate
    GERS, NE sub-block inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002953 — Cherokee IOOF Lodge No. 219

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Two-story flat-roof red-brick plains commercial L-shaped lodge, north facade 60ft east facade 25ft, east stepped roofline rusticated frieze pilasters three second-story sash windows shingle awning over two doors/fixed windows, north pilasters white-brick friezes/art-deco enrichments six second-story sash windows, Cherokee Lodge No.219 IOOF marker, garage doors north ground floor in photo. Photos 1-2 viewed.

## Match decision

Chosen GERS `55c5ec62-03f1-4a30-841b-8dc2ab94553b` v4, score 18.1, dist 21.9 m,
area 3546.2 m², sources Microsoft ML Buildings. identity_held merged duplicate GERS with Cherokee Armory: 3546m2 whole-block footprint 21.9m away; L modelled at NE sub-block at nomination 18.3m north/7.6m east legs; placement inferred, do not treat anchor as verified.
Anchor = footprint ring vertex-mean (-98.35663781, 36.75622238), never the NRHP point
(-98.35718710499998, 36.75643133300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 7.2 m / total 7.9 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/2.5/2.5/3/2 = 2.60; Verdict: HELD.
Largest discrepancy: merged duplicate-GERS whole block, NE sub-block placement inferred; north six-window facade, pilasters/friezes and garage doors barely read.
Fix: North six windows enlarged, garage doors enlarged with lintel bands, pilasters multiplied with caps, white frieze panels enlarged, east stepped roofline blocks, shingle awning deepened with supports, marker panel enlarged. Merged duplicate-GERS NE sub-block placement unchanged/inferred.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 84002953 Cherokee IOOF Lodge No. 219
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: merged duplicate-GERS whole block, NE sub-block placement inferred; north six-window facade, pilasters/friezes and garage doors barely read.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): L-shaped two-story brick lodge and shingle awning present at nomination leg dims. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: stepped east roofline weak; marker lettering absent, no spurious dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged duplicate-GERS/inferred NE sub-block unchanged; six-window facade/pilasters/garage doors now read.
footprintProblem: merged
