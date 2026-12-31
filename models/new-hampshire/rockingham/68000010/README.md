---
nrhp_ref: 68000010
name: Moffatt--Ladd House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 154 Market St.
gers_id: dea37a15-bb9b-483d-b1ed-37e11e658c39
overture_version: 3
status: held
lon: -70.7585421
lat: 43.0788394
eave_height_m: 10.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000010
sculpt: sculpt.py
anchor:
  lon: -70.7585421
  lat: 43.0788394
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000007750e4a48bb051c06321df4a1b8a45403b1856968db051c0d6fc9d92188a4540a675c01a8cb051c0ad9dcd4f168a454046eee9ea8eb051c06ed45460128a45408eb7f0178eb051c02d75351e118a45402b77555689b051c065a318c5178a4540076d286b8ab051c06ad0e16b198a454066d185a28ab051c08ea6c4bf198a45406616a1d88ab051c01cbdd0121a8a45407750e4a48bb051c06321df4a1b8a4540
  bbox:
  - -70.758723
  - 43.0786474
  - -70.7583824
  - 43.0789579
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 68000010 — Moffatt--Ladd House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1763 Moffatt-Ladd, 3-story late Georgian ~42ft square, wood frame clapboard, quoins, 3 end chimneys, main facade 5 bays, 1st segmental pediments, 2nd swan-neck pediments, 3rd reduced windows against elaborate cornice, hip roof cut flat deck captain's walk balustrade urn finials, garden flat arches rusticated voussoirs, counting house right 1810 (separate candidate, not modelled). Photos viewed front/garden: pale 3-story 5-bay, hip, chimneys, fence.

## Match decision

confident: top score93.7 dist1.3 area329.7; footprint main square u-8.5..8.3 v-3..10.3 plus SW rear ell tail v-22.5..-3 modelled lower; counting-house candidate 72.0m2 rejected as separate building. Chosen GERS `dea37a15-bb9b-483d-b1ed-37e11e658c39` v3, score 93.7, dist 1.3 m,
area 329.7 m². Anchor = footprint ring vertex-mean (-70.7585421, 43.0788394),
never the NRHP point (-70.75868838727092, 43.07872620553391).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -45°).
2. Openings/features: bay rhythm, doors/windows/dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, cupola/balustrade as documented.

5. Fix: main block narrowed to ~42 ft square (12.8x12.9 m, was 15.2 m wide); rear ell shrunk/lowered so it no longer dominates; all three end chimneys restored onto main block (third was on ell); garden rusticated arches added on rear face.

Heights eave 10.2 m / total 13.0 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos sufficient (Photos PDF placeholder where noted; photos in Text PDF).

## Judge reviews

# Judge review — 68000010 Moffatt--Ladd House
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Long rear ell dominates and third chimney sits on ell, not main block; verify/shrink ell, restore 3 end chimneys and ~42ft-square main plan.
footprintProblem: complex
3-story hip-roof main block with flat deck/captain's walk rails and quoin boxes present; main plan 15.2m wide vs ~12.8m square evidence.
Front 5 bays x 3 floors with reduced third-floor windows and pediment boxes match; swan-neck detail token.
Pale clapboard/dark roof plausible; garden rusticated arches absent.
Footprint 329.7 m2 includes SW rear ell tail; complex fit only fair, counting house correctly excluded.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Rear ell's long side wall is blank and ell shape/underfill of the 329.7 m2 complex footprint remains unverified.
footprintProblem: complex
Improvement vs prior 3.20 in massing only: main block is now ~42 ft square, ell is shrunk/lowered, all three end chimneys are on the main block, and garden arches are added.
Regression/offset vs stage 3: shrinking the ell exposes a long blank side elevation, so openings drop and mean is unchanged despite the correct main-block fix.
