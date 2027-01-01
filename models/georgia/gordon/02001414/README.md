---
nrhp_ref: '02001414'
name: Taylor, William, House
state: georgia
county: gordon
city: Resaca
address: 3032 Battlefield Parkway
gers_id: 6e6bf292-9b1e-4644-a99f-c3664bf0b53a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive match score 30.1 dist 9.9m, main-block-only footprint
  (final judge identity_held; no leaveOffMap)
lon: -84.94334245
lat: 34.58136297
eave_height_m: 3.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001414
sculpt: sculpt.py
anchor:
  lon: -84.94334245
  lat: 34.58136297
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c93ec8b2603c55c07c687ae46a4a4140b12da814603c55c05fe57569684a414011983dbf5e3c55c041b22550694a414029a95d5d5f3c55c0c97553ca6b4a4140c93ec8b2603c55c07c687ae46a4a4140
  bbox:
  - -84.943402
  - 34.5813114
  - -84.9432829
  - 34.5814145
publishable: false
footprint_problem: too-small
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
    iteration continues; assumptive match score 30.1 dist 9.9m, main-block-only footprint
    (final judge identity_held; no leaveOffMap)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001414 — Taylor, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/3/3/3/2 = 2.80 HELD (JUDGE.md, footprintProblem: too-small); stage-5 fix awaiting re-judge.

## Evidence

c.1913 one-and-half-story frame central-hall house, side-gable main roof + rear ell gable, raised-seam metal roof, weatherboard, brick pier foundation, two interior brick chimneys in main block + one in ell, symmetrical three-bay front with three gabled dormers, front wrap-around porch, mixed 1/1,2/2,6/6,9/9 double-hung sash. Photos 1-2 viewed (front/side, porch, dormers).

## Match decision

Chosen nearest score 30.1, dist 9.9m, area 72.9m2; assumptive <=25m, identity_held. Rectangle 9.0x8.0m fits main block only; porch/ell excluded from ML footprint and modelled projecting, flagged.
Chosen GERS `6e6bf292-9b1e-4644-a99f-c3664bf0b53a` v4, score 30.1, dist 9.9 m,
area 72.9 m², Overture height 3.423227071762085, sources ['Microsoft ML Buildings'].
Identity confidence: assumptive nearest, identity_held; footprint main-block only.
Anchor = footprint ring vertex-mean (-84.94334245, 34.58136297), never the NRHP point [-84.94326350499995, 34.58149020900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -67.6°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): main roof bulk reduced (ridge 7.4 to 6.65 m, overhang 0.35), three gabled dormers enlarged/repositioned to read as three, wrap porch and rear ell pulled in toward main-block footprint, chimneys lowered to 7.6 m total.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: footprintProblem too-small stands - 72.9 m2 rectangle covers main block only, porch/ell still project beyond it (flagged for redraw); identity_held.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 02001414 (Georgia j-ga12, independent judge, local only)

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: main roof is oversized/steep, three front gabled dormers read as two, and porch/ell project well beyond the main-block-only footprint
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

One-and-half-story frame central-hall mass, side-gable roof, rear ell, wrap porch, dormers and three brick chimneys read against Photos 1-2; symmetrical three-bay front is partly obscured by porch. Weatherboard/raised-seam metal palette plausible, mixed sash sizes not distinguished, brick piers token. Assumptive match (30.1, 9.9 m, identity_held); 72.9 m2 rectangle covers main block only, porch/ell excluded.
Regression/detail check: Windows/dormers regular; chimneys present, no signage invented. Reduce roof bulk, add third dormer, flag footprint redraw.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Roof bulk is reduced and three dormers now read, but the footprint covers the main block only — wrap porch and rear ell still project well beyond it — and identity remains held.
footprintProblem: too-small

Evidence: Re-read Section 7 in cache-ga12 (c.1913 1.5-story frame central-hall house, side-gable main roof/rear-ell gable, raised-seam metal roof, three brick chimneys, weatherboard, brick piers, wrap-around front porch, symmetrical three-bay front with three gabled dormers, mixed sash) and viewed Photos 1-2. Fresh render /tmp/rj-ga12/02001414-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — main block, ell, porch and chimneys read; metal roof still steep/large in render though reduced to 6.65 m ridge. Openings/bays 3 — three dormers now distinguishable (third partial at edge), front three bays partly obscured by porch, sash bow-tie/clipped. Features 3 — porch columns/rail, dormers and three chimneys present; brick piers token, mixed sash sizes not distinguished. Materials/color 3 — weatherboard/raised-seam metal palette plausible. Footprint fit 2 — assumptive match (30.1, 9.9 m, identity_held); 72.9 m2 rectangle is main-block only, porch/ell excluded and modelled projecting.
Regression/detail check: Dormers/windows regular, no signage invented, porch/ell pulled in without removing documented features. Next fix: verify identity and redraw/extend footprint to include porch/ell; then front-bay legibility.
