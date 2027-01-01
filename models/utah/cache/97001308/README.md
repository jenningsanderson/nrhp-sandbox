---
nrhp_ref: 97001308
name: Pond, Martin and Martha, Farmstead
state: utah
county: cache
city: Lewiston
address: 320 South 800 West
gers_id: 11309c52-f95a-44d9-884f-10fa94e13b28
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.86432113
lat: 41.97202
eave_height_m: 4.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001308
anchor:
  lon: -111.86432113
  lat: 41.97202
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e9633e2050f75bc015f3bdd06dfc4440e29d32ed51f75bc0fdb0efd46dfc4440297ba6f251f75bc0bf1bc17c68fc4440fba01d2650f75bc0d65d8f7868fc4440e9633e2050f75bc015f3bdd06dfc4440
  bbox:
  - -111.8643767
  - 41.9719382
  - -111.8642655
  - 41.9721018
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001308 — Pond, Martin and Martha, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Pond Farmstead main house c.1894/1899: 1.5-story drop-sided Victorian Eclectic central-block-with-projecting-bays, Eastlake detailing, multiple gabled roof, asymmetrical facade/plan, projecting bay, scroll-work + fishscale gables (east front, west rear, north), fan/bulls-eye brackets, 3 hipped dormers fishscale-sided (2 south, 1 north), wide cornice returns; 5 agricultural outbuildings/silos not modelled. Photo p.1 viewed (front gable bay, dormer, siding). Front east per text.

## Match decision

Single candidate inside NRHP polygon (polygon-overlap 1.00 of footprint), 164 m2, 707 m from polygon point (farmstead polygon centroid, not building point); accepted as main house by overlap+size, identity_held (which farmstead building unverified).
Anchor = footprint ring vertex-mean (-111.86432113, 41.97202),
never the NRHP point [-111.87056870747902, 41.97032644503734]. Footprint 163.9 m2,
dist 707.3 m, score 30.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 8.4 m. 1.5 stories + multiple gables from photo/text.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

3 hipped dormers enlarged, projecting bay, Eastlake brackets/fishscale disc, openings all elevations. Which farmstead building this footprint is remains unproven from cache.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 97001308 Pond, Martin and Martha, Farmstead (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held polygon overlap only; stays HELD.

Final scores: 3/2/2/4/2 = 2.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Single footprint inside farmstead polygon 707 m from polygon point does not prove it is main house vs outbuildings; elongated 9.2x18.1 m trace, dormers/brackets/fishscale weak, sides blank.
footprintProblem: unsure-match
Fix instructions: Prove which farmstead building; 3 hipped fishscale dormers, projecting bay, Eastlake brackets.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/2 = 3.30
Verdict: HELD
Largest discrepancy: Single footprint inside farmstead polygon does not prove main house vs outbuildings; dormers/brackets/fishscale/projecting bay improved but elongated 9.2x18.1 m trace drives form.
footprintProblem: unsure-match
Regression check: No regression: regular openings all elevations, hipped dormers enlarged, gable/bay silhouette closer to photo.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Identity-held stays HELD, footprint <3.
