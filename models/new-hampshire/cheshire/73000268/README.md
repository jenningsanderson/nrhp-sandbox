---
nrhp_ref: 73000268
name: Cooke, Noah, House
state: new-hampshire
county: cheshire
city: Keene
address: W of Keene on Daniels Hill Rd.
gers_id: 55b415dd-c1ff-470a-963e-bd0ad89970f7
overture_version: 4
status: held
lon: -72.339420625
lat: 42.9246715
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000268
sculpt: sculpt.py
anchor:
  lon: -72.339420625
  lat: 42.9246715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008e76dcf0bb1552c038f92d3a59764540255cc823b81552c0f5d555815a764540437573f1b71552c0677dca31597645401a16a3aeb51552c01f9dbaf259764540732d5a80b61552c0b80721205f7645405969520aba1552c09a22c0e95d76454030bc92e4b91552c0d097defe5c764540f33b4d66bc1552c07880272d5c7645408e76dcf0bb1552c038f92d3a59764540
  bbox:
  - -72.339624
  - 42.924597
  - -72.339214
  - 42.924778
publishable: false
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000268 — Cooke, Noah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1791 2.5-story central-chimney frame saltbox, main about 30x40ft, 5-bay facade center door, 12/12 sash, earlier 1.5-story rear wing at right angles + carriage sheds, slate roof, moved 1973 to Daniels Hill Rd. Photos viewed: white clapboard, steep gable/saltbox, big central brick chimney, side door+2 windows gable end.

## Match decision

ASSUMPTIVE identity_held/merged: only candidate 55b415dd 418.1m2 polygon-overlap 1.00 score30 dist108.4m from locator point; outline far larger than 30x40ft main+wing (merged sheds/other mass), main+wing modelled inside it, placement within outline unverified.
Chosen GERS `55b415dd-c1ff-470a-963e-bd0ad89970f7` v4, score 30.0, dist 108.4 m,
area 418.1 m², name None, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-72.339420625, 42.9246715), never the NRHP point
(-72.33965789266693, 42.92571840702345).

## Model / stages / heights

1. Massing: footprint-rooted main block/roof form per nomination (u at 2°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/columns/steps, cupola/tower as documented.
5. Stage-5 fix (judge 3/4/3/4/2, HELD, merged footprint): footprint/identity unfixable in geometry — nomination-size 40x30ft main kept inside merged 418m2 outline, placement still unverified/noted. Geometry improved: symmetric gable replaced by true saltbox (steep front slope, long rear slope, ridge shifted front), entry hood + posts and shutters flanking regular front sash added. Window regularity/silhouette regression-checked.

Heights eave 5.6 m / total 8.6 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm; gaps flagged
in match decision. Mapillary not used — NPS text/photos were sufficient
(Hutchinson photos are in its Text PDF; its Photos PDF is not digitized).

## Judge reviews

# Judge review — 73000268 Cooke, Noah, House
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Verify/rematch placement inside the 418 m2 merged outline; model occupies only a small unverified part of it.
footprintProblem: merged
Main block is correctly 12.2x9.1 m (40x30 ft), five-bay centre-door front, 12/12 rhythm and big central chimney match Section 7/photos.
Earlier 1.5-storey rear wing at right angles plus carriage shed are present, but roof is a plain symmetric gable and entry hood/shutters seen in photo are absent.
White clapboard, slate-grey roof and brick chimneys are right.
Footprint is assumptive/merged: 418 m2 outline (33x20 m bbox) vs modelled house+wing, 108 m from locator; identity/placement within outline unverified, so footprint fit fails the bar.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Verify/rematch placement inside the 418 m2 merged outline; identity/placement still unverified.
footprintProblem: merged
True saltbox roof (steep front, long rear, ridge shifted front), entry hood/posts and regular shuttered front sash fix the stage-3 geometry faults with no window/silhouette regression.
Improvement from prior 3.20, but footprint fit 2 keeps it HELD despite the mean clearing 3.5.
