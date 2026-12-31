---
nrhp_ref: '88001945'
name: Warnock, Dr. Francis B., House
state: iowa
county: Ida
city: Battle Creek
address: 201 Maple St.
gers_id: de808470-e0a0-4c7b-84e3-f1aaf3cb6acb
status: finished
held_reason: null
lon: -95.60063720
lat: 42.31580047
eave_height_m: 7.9
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001945.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001945.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001945
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.60063720
  lat: 42.31580047
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000ebe3a1ef6ee657c00917f2086e284540a8e507ae72e657c0dfc5562b6e2845407e7d63be72e657c0707841446a284540c17bfdff6ee657c0050a06216a284540ebe3a1ef6ee657c00917f2086e284540
  bbox:
  - -95.6007534
  - 42.3157388
  - -95.600521
  - 42.3158621
publishable: true
---

# 88001945 - Warnock, Dr. Francis B., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD** (independent judge mean 3.20). Nomination
Text+Photos PDFs digitized and read/viewed (cache-first in iowa nps-cache,
sequential fetch, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1899 Barber-influenced Queen Anne/Colonial Revival, 64x38.5 ft (19.5x11.7 m) 2.5-story, hipped roof with 3 gabled sections, irregular rectangular plan, clapboard, Sioux Falls red granite foundation, wood shingle curving gable ends, cresting at gable apexes, round porch turret + polygonal tower behind it, wraparound porch round columns, 2 large Palladian windows sawtooth dentils/keystone/Corinthian pilasters/leaded glass, dentils, ribbonwork over porch entry. Photos 1 east front+turret, 2 north gable, 3 west rear, 4 south side+garage (garage noncontributing, not modelled).

## Match decision / footprintProblem

Assumptive match VERIFIED at sculpt: candidate de808470 named 'Inn At Battle Creek' (house rehabilitated as restaurant/lodging per nomination), footprint 19.2x13.2 m vs nomination 64x38.5 ft (19.5x11.7 m) + wraparound porch/turret - dimension/name convergence despite 15.8 m NRHP-point offset (point falls south of footprint). Identity confirmed; anchor unverified.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts.
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date ticks, foundation. Candidate = stage 3, independently judged HELD (see JUDGE.md); stage 5 fix built, held pending re-judge.

## Palette / heights

Pale clapboard, red granite foundation, dark hipped/gabled roofs + tower cone, pale porch. Eave 7.9 m, total 13.6 m (nomination dimensions where given, else photo proportion).

## Gaps

- Garage (noncontributing, Photo 5) not modelled; ribbonwork/leaded glass simplified; gable-section junctions approximated.
- Independent judge run 2026-12-31; see quality scores above, not fabricated.

## Independent judge (2026-12-31, did not sculpt)

Scores: massing 3.5, openings 2.5, features 3.0, materials 3.5, footprint fit 3.5; mean 3.20. Verdict HELD. footprint_problem: none — Named 'Inn At Battle Creek' footprint 19.2x13.2m vs documented 64x38.5ft+porch/turret; identity confirmed despite NRHP point offset. Full critique/fix instructions in `JUDGE.md`: 2.5-storey clapboard mass, hipped roof with gables, polygonal tower and wraparound porch are present and footprint dims converge, but tower cone is squat vs tall spire in photos, round porch turret reads detached at corner, Palladian windows/dentils/ribbonwork/cresting/shingle gable ends not legible, and many windows are bowtie/X distortions. Chimney oversize. Fix: raise tower spire, integrate turret into porch roof, regular sash + two Palladian windows, shingled curving gables with cresting, porch columns/rail, reduce chimney.

## Stage 5 fix (2026-12-31, held pending re-judge)

Tower cone raised to a tall spire (cone to 15.0 m + finial 15.6 m); round porch turret moved into the porch corner and enlarged so it reads integrated with the porch roof, with tangent sash; all windows regular sash (no bowtie/X), two Palladian windows rebuilt with arched centre, sidelights, pilasters and dentil ticks; gable ends shingled (roof material) with cresting finials/ridge ticks; ribbonwork band over porch entry; porch columns/rail clarified; chimney reduced. Largest judge discrepancy addressed first; regular windows throughout, no bowtie/X openings. Not yet re-judged: status remains **HELD** with the stage-3 independent scores above; candidate = stage 5 (`rounds/stage-5.gltf`, `render.png` re-rendered).

## Re-Judge update (2026-12-31, independent, did not sculpt/fix)

Verdict **PASS**, mean 3.50 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5); footprint_problem: none; status: finished; publishable: true. Prior mean 3.20 (+0.30). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Largest discrepancy: Borderline pass: tall polygonal tower spire, integrated round porch turret, wraparound porch with columns/rail, regular sash, Palladian windows, shingled gables with cresting and pale clapboard/red-granite palette now match nomination photos/text; footprint 19.2x13.2 m converges with documented 64x38.5 ft + porch/turret. Remaining limits: chimney still tall, ribbonwork/dentils token, gable junctions approximated. Fixes: Optional: reduce chimney, sharpen Palladian dentils/keystone and ribbonwork, clarify dormer/gable junctions. Regression/detail: Improved openings/features (+1.0/+0.5, regular sash/Palladians, spire+turret silhouette); no regression, no invented features beyond documented cresting/finials. Evidence: nomination Text+Photos from iowa nps-cache, prior JUDGE.md, stage-5 render.png/candidate.gltf (candidate hash = rounds/stage-5.gltf). Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
