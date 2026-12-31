---
nrhp_ref: '80004037'
name: Cain House
state: west-virginia
county: pleasants
city: St. Marys
address: Creel St. and Riverside Dr.
gers_id: ff6a698a-0397-47de-8fe9-6d89d50b8960
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.20952919999999
lat: 39.38903042
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004037
anchor:
  lon: -81.20952919999999
  lat: 39.38903042
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000350708e6684d54c099d9e731cab14340aecd10d8664d54c0cf543ebac7b14340d236fe44654d54c09ec431dccab143405f419ab1684d54c043f7f6f8ceb1434083458f29694d54c0256eba0aceb14340118aada0694d54c090662c9aceb143401da8f8646a4d54c038691a14cdb143408e63daed694d54c0cd70a884ccb143409ac640e86a4d54c0e0298991cab1434094f59b89694d54c0047c6decc8b14340350708e6684d54c099d9e731cab14340
  bbox:
  - -81.2096501
  - 39.3889077
  - -81.209306
  - 39.3891288
publishable: false
footprint_problem: documented
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004037 — Cain House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` … `stage-5.gltf` (stage-4 = judged HELD candidate, stage-5 = candidate, pending re-judge).
Render in `render.png`.

## Evidence

1850 Cain House / Alexander Creel Tavern: large red-brick two-story gable-roofed building, technically L-plan (river end a full bay wider), eight-bay symmetrical front (NE) facade with recessed centre entrance, broad double-hung windows with sandstone lintels/sills, two secondary front entrances, full cornice and empty frieze on river/Creel facades, shallow raking cornices on ends, southeast end near-blind with attic window + service entrance, two-tier porch filling rear angle, twin interior chimneys over raised-seam metal roof. Photo 1 viewed: long 2-story brick front, 7-8 bays, centre door, end chimneys, shallow gable.

## Match decision

Top candidate score 90, point-in-footprint, 374 m2 L-plan 25.9x18.9 m, margin 88. Identity verified vs Creel St/Riverside Dr address and L-plan in footprint; rear two-tier porch angle is the footprint notch. No merge.
Anchor = footprint ring vertex-mean (-81.20952919999999, 39.38903042),
never the NRHP point [-81.20954804899998, 39.38909374900004]. Footprint 374.4 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Second candidate: b43474ca score 1.9 area 513.3 name None.
Confidence: high. Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.6 m. Eave 6.4 m / total 9.6 m (ridge; chimneys 10.2) from two stories + gable attic in Section 7/photo; Overture height 3.83 m is a low ML estimate, not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Fix round WV3a (stage-5, pending re-judge)

Applied JUDGE.md fix instructions (evidence re-checked in cache-wv3). Front first floor corrected to seven openings (centre + secondary doors in outermost bays + four windows between; eight second-floor windows kept) with sandstone lintels/sills; solid rear-porch block replaced by two open tiers (posts/decks/roof/rails) in the L angle; paired river-side doors added under a single-story porch; SE attic window moved into the gable; full cornice/frieze restricted to Creel front + river end with shallow raking cornice on SE gable slopes. Stage-5 = candidate.gltf (hash-verified); render.png regenerated. Verdict remains HELD pending independent re-judge; no self-judging.

## Judge reviews

# JUDGE — 80004037 Cain House

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photo 1 (front NE + NW side) in cache-wv3 (1850, large red-brick two-story gable-roofed L-plan, river end a full bay wider, eight-bay symmetrical front with recessed centre entrance, two secondary entrances in the outermost bays, broad double-hung windows with sandstone lintels/sills, full cornice/empty frieze on river and Creel facades, shallow raking cornices on ends, SE end near-blind with attic window and service entrance, paired river-side doorways under a single-story porch, two-tier porch in the rear L angle, twin interior chimneys over raised-seam metal roof); render.png (SE end/rear) and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | L-plan two-storey brick mass and twin chimneys present; intersecting cross-gable and a solid rear-porch block make the roof/rear read heavier and more complex than the shallow gable in Photo 1. |
| Openings/bays | 2.5 | Front has six first-floor windows plus centre and two secondary doors (nine openings); Photo 1/Section 7 show seven (secondary doors replace the outermost bay windows, four windows between). Paired river-side doors missing; SE attic window sits at second-floor height, not in the gable. |
| Features | 2.5 | Cornice/frieze band and chimneys present, but the two-tier rear porch is a solid cream slab with posts buried in it, the single-story river porch is absent, and sandstone lintels/sills and raking cornices are missing. |
| Materials/color | 3.5 | Red brick and dark raised-seam metal roof family correct; porch slab cream is not a documented material and cornice band wraps elevations that should have shallow raking cornices. |
| Footprint fit | 3.0 | Score-90 point-in-footprint, 374 m2 L-plan extents traced; the solid rear porch fills the L notch outside the footprint polygon instead of sitting as an open porch in the angle. |

Final scores: 3.0/2.5/2.5/3.5/3.0 = 2.90
Verdict: HELD
Largest discrepancy: The eight-bay front is over-opened (nine first-floor openings vs the documented/photographed seven) while the documented river-side paired doors and porch are absent and the rear two-tier porch is solid.

Specific fix instructions:
- Front first floor: keep centre door, secondary doors in the outermost bays, and only the four windows between them; keep eight second-floor windows; add sandstone lintels/sills.
- Replace the solid rear-porch block with two open tiers (posts, deck, roof) inside the L angle; add paired river-side doorways under a single-story porch.
- Move the SE attic window into the gable above the eave; restrict full cornice/frieze to river/Creel facades and use shallow raking cornices on the ends.
- Regression/detail pass: second-floor bay rhythm regular, but first-floor rhythm is a regression against Photo 1; silhouette chimneys/gable broadly correct. No prior judged round.

footprintProblem: solid rear porch fills the L-plan notch outside the footprint polygon

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv3 nomination Section 7/Photo 1 (80004037-1), sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf, hash-verified). Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.0 (L-plan two-storey brick mass, twin chimneys and wider river leg present, but intersecting cross-gable/dark roof still dominate the shallow gable in Photo 1 and chimneys read as stubs); Openings/bays 3.5 (front corrected to seven first-floor openings — centre + outermost secondary doors + four windows — with eight second-floor sash, paired river doors and SE attic window in the gable; SE service entrance is commented out in sculpt.py line 42 and absent in render); Features 3.0 (open two-tier rear porch posts/decks/rails, single-storey river porch, front sandstone lintels/sills and restricted cornice/raking cornice added, but rear tiers still read as cream-enclosed slabs in render and lintels/raking detail are token); Materials/color 3.5 (red brick/dark raised-seam metal correct, cream porch material undocumented); Footprint fit 3.5 (374 m2 L-plan extents traced, porches now open/documented in the notch and projecting at river side rather than a solid block). Regression: front bay rhythm now regular/correct, no duplicated openings; roof silhouette remains heavier than photo.

Final scores: 3.0/3.5/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: The cross-gabled dark roof and cream-enclosed read of the rear two-tier porch dominate the SE/rear render against Photo 1's shallow gable, and the documented SE service entrance is missing (commented out), despite the corrected eight-bay front and paired river doors.
footprintProblem: documented porches fill/project beyond the L-plan notch outside the footprint polygon (now open, not solid)
