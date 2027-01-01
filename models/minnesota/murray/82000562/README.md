---
nrhp_ref: '82000562'
name: Dinehart-Holt House
state: minnesota
county: murray
city: Slayton
address: 2812 Linden Ave.
gers_id: 909bfd59-407f-41e2-a8ff-ffd0c3536c73
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; footprint may include museum additions
lon: -95.75526379
lat: 43.9849872
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000562.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000562.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000562
sculpt: sculpt.py
anchor:
  lon: -95.75526379
  lat: 43.9849872
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000004496163f57f057c05a8b057415fe454044d5f90159f057c06cc8e47915fe4540c152020759f057c0dfeb5a3112fe454063f7787c56f057c00f70f72812fe454098970d7c56f057c09781148612fe454099cb571355f057c01a040c8112fe4540cf6bec1255f057c00e5652dd12fe45405e6e8b8d54f057c0e4d6a4db12fe45406a8f728b54f057c05bed612f14fe4540a5ec3e1155f057c0856c0f3114fe4540b10d260f55f057c08a0fa26b15fe45407bf42b4256f057c0dd0dfd6e15fe4540b094c04156f057c0a7e095c915fe45407a36ab3e57f057c0661f1acc15fe45404496163f57f057c05a8b057415fe4540
  bbox:
  - -95.7554338
  - 43.9849292
  - -95.7551602
  - 43.9850402
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; footprint may include museum additions
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000562 — Dinehart-Holt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Dinehart-Holt House: 2.5-story clapboard on limestone foundation, irregular plan, complex gable roofline, Stick/Queen Anne elements; pedimented full front porch with turned posts and scroll-sawn brackets, stickwork panels, semicircular gable windows, angled-corner window bays with pendants, oculi, fluted chimneys. Section 7 read; Photos PDF viewed (front gable, porch, side bay).

## Match decision

Chosen GERS `909bfd59-407f-41e2-a8ff-ffd0c3536c73` v4, score 43.5, dist 21.5 m,
area 223.9 m², sources OpenStreetMap, Microsoft ML Buildings, margin 24.7 over next candidate.
Score 43.5 with exact Overture name 'Dinehart-Holt House', dist 21.5 m, area 223.9 m2, margin 24.7; irregular 22x12 m outline fits irregular plan (may include museum-era additions).
Anchor = footprint ring vertex-mean (-95.75526379, 43.9849872), never the NRHP point
(-95.75491461099995, 43.984873364000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.9×12.3 m frame (u at 180°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 6.0 m / total 9.6 m. Eave 6.0 m / total 9.6 m from 2.5 stories and photo proportion.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 82000562 Dinehart-Holt House

Scores: 3/3.5/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: complex irregular plan/roofline is simplified into two rectangular gabled blocks filling a footprint that may include later museum additions
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Light clapboard, pedimented full front porch with columns, oculus/semicircular gable window, side bay, stickwork band and two chimneys capture the documented Queen Anne/Stick character, and the exact Overture name supports identity. But the angled-corner bay is a plain box, turned posts/scroll brackets are absent, and the 22 m outline is rectangularised. Regression/detail: stage-3 = candidate; windows regular, porch pediment is a pyramid approximation, no invented dormers.
