---
nrhp_ref: '11000184'
name: Cusseta Industrial High School
state: georgia
county: chattahoochee
city: Cusseta
address: 113 Sandy Rd
gers_id: d59cfe58-2227-4b0d-8e95-8e15481e2585
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; second candidate chosen, nearest too small
lon: -84.7723467
lat: 32.30170272
eave_height_m: 3.6
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000184
sculpt: sculpt.py
anchor:
  lon: -84.7723467
  lat: 32.30170272
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0c8f2646d3155c0c5d10b2da12640406e6699ea6e3155c06ccec133a12640405624cbee6e3155c0fece9b2f9b264040c85812456d3155c03a8b28379b264040e0c8f2646d3155c0c5d10b2da1264040
  bbox:
  - -84.7723958
  - 32.3016109
  - -84.7722943
  - 32.3017945
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; second candidate chosen, nearest too small
  sculptor_agent: 8fa42212-29d3-46ac-97c3-1d34dafa0a16
  judge_agent: 378a1bf2-2a64-4333-8c3f-c5490d86ba0e
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000184 — Cusseta Industrial High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf`
(= candidate, judge fix round). Status held: awaiting re-judge.

5. Judge j-ga2 3/3/3/3/2=2.8 HELD (T plan absent). Stage-5 fix: industrial front room now projects 1.55m beyond the rectangular footprint (documented T plan; footprint departure explicit, identity still held), entrances recessed each side, solid base replaced by brick piers, chimney dark brick material. Awaiting re-judge.

## Evidence

1930 Rosenwald 'Two-Teacher Community School': one-story frame, weatherboard, brick piers, T plan - two classrooms in side-gable main block, industrial classroom in cross-gable front room, recessed entrance each side of front gable (small porches), sash-window bank across front, two banks of six windows across back, asphalt-shingle side-gable roof, exposed rafter ends/brackets, brick chimney venting classroom stoves. Photos PDF not digitized (1.9KB placeholder) - text-only.

## Match decision

Chosen d59cfe58 score 38.1, dist 1.9m, area 184.8m2, 20.3x9.5m, Overture height 5.7m. Nearest bb38d702 (score 39.5, 0.5m) explicitly REJECTED: 41.6m2 is far too small for the documented three-room school. identity_held: margin is negative vs rejected nearest; footprint rectangle lacks the T projection; stage-5 models the documented projection beyond the footprint (flagged departure).
Anchor = footprint ring vertex-mean (-84.77234670, 32.30170272), never the NRHP
point (-84.77237542699999, 32.301593499000035).

## Model / stages / palette / heights

1. Massing rooted in the footprint outline/sub-blocks per evidence.
2. Openings/features: bay rhythm, doors, windows per Section 7/photos.
3. Refinement: bands, porch/towers/chimneys/signage bands as documented;
   lettering not modelled.
Heights eave 3.6 m / total 5.7 m. Palette wall
[0.88, 0.86, 0.8, 1], roof [0.3, 0.3, 0.32, 1], accent [0.25, 0.28, 0.3, 1], texture
wood. Gaps/inference: Text-only; front orientation (+v/east) and cross-gable projection depth inferred; colours inferred (weatherboard/asphalt); identity_held per match note.
Mapillary not used.

## Judge reviews

# Judge — 11000184 Cusseta Industrial High School (independent judge j-ga2)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: The documented T-shaped plan is absent — the cross-gable industrial room is flush inside a rectangular footprint instead of projecting at the front with recessed entrances each side.
footprintProblem: wrong-shape

Evidence: Nomination Section 7 text only; Photos PDF is a 1.9 KB not-digitized placeholder. Text: 1930 Rosenwald two-teacher school, one-story frame/weatherboard on brick piers, T plan (two classrooms in side-gable main block, industrial classroom in cross-gable front room), recessed entrance each side of the front gable sheltered by small porches, sash bank across the front, two banks of six windows across the back, asphalt-shingle side-gable roof, exposed rafter ends/brackets, brick stove chimney. Render viewed (cache-ga2/judge-j-ga2/render-11000184.png).

Critique: Massing/roof 3 — one-story side-gable block with a cross-gable is recognisable, but the front room does not project, so the defining T silhouette is lost and roof overhangs look heavy. Openings/bays 3 — front sash bank and back six-window banks are coded and regular; in render the front bank is partly swallowed by the cross-gable/porch geometry and entrances do not read as recessed. Features 3 — small porches, brackets and chimney present; brick piers are rendered as a solid dark base slab, and the chimney uses the wall (wood) material instead of brick. Materials/color 3 — pale weatherboard and dark asphalt are plausible inference; no photo colour evidence. Footprint fit 2 — chosen footprint (score 38.1, 1.9 m, 184.8 m2) was preferred over a too-small nearest neighbour on size convergence, but its rectangle lacks the T projection and identity remains held (negative margin vs the rejected nearest); porches/steps also project outside the footprint.

Regression/detail check: Window banks stay regular; no spurious dormers/chimneys. Detail failure is plan/silhouette (missing T projection), plus solid base vs piers. Fix round: model the projecting front room and recessed entrances explicitly (flagging footprint departure), break the base into piers, give the chimney brick material, and verify identity/orientation before any pass.

## Re-judge — rj-ga2 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 4/2/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: The projecting industrial front room now gives the T plan, but its front sash-window bank and the recessed entrances do not read in the render — the front gable face is effectively blank and one entrance porch/steps reads detached.
footprintProblem: wrong-shape

Evidence: Re-read Section 7 in cache-ga2 (1930 Rosenwald two-teacher school, one-story weatherboard on brick piers, T plan with cross-gable industrial front room, recessed entrance each side sheltered by small porches, sash bank across front, two banks of six across back, asphalt side-gable roof, exposed rafter ends/brackets, brick stove chimney); Photos PDF not digitized, text-only. Fresh render cache-ga2/rj-ga2/render-11000184.png viewed; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 4 — T projection, cross-gable and side-gable main block now match the documented plan, piers replace the solid slab. Openings/bays 2 — front bank/entrances are coded but occluded/bow-tie in render, back banks cannot be verified from this view, and only one small porch reads clearly. Features 3 — piers, brackets, porches and dark brick chimney present; porch columns/steps are spindly and partly detached. Materials/color 3 — pale weatherboard/dark asphalt plausible inference, no photo colour. Footprint fit 2 — rectangular footprint lacks the T projection so the model deliberately departs 1.55 m beyond it, and identity remains held (negative margin vs rejected too-small nearest); no name/address convergence to confirm identity/orientation.
Regression/detail check: Window banks remain regular in code with no invented dormers; detail failure is rendering/legibility of the front bank and entrances, plus the unresolved footprint/identity mismatch. Next fix: verify identity/orientation, then make front sash bank, both recessed doors and both porches render as regular openings on the correct faces.
