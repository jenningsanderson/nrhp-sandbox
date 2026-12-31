---
nrhp_ref: 85000258
name: Smithfield Tithing Office
state: utah
county: cache
city: Smithfield
address: 35 W. Center
gers_id: 6ff5cdb4-56b4-436f-8617-3f918fa88552
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.83368625
lat: 41.83677128
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000258
anchor:
  lon: -111.83368625
  lat: 41.83677128
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003724a4245af55bc0278d2cf41ceb44406010470d5cf55bc04a07ebff1ceb4440c54b81165cf55bc0172eabb019eb44409c5fde2d5af55bc05ef415a419eb44403724a4245af55bc0278d2cf41ceb4440
  bbox:
  - -111.8337456
  - 41.83672
  - -111.8336269
  - 41.8368225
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

# 85000258 — Smithfield Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1912 one-story brick bungalow tithing office, low-pitch wide-overhang hip roof (Prairie influence), concrete foundation, small rectangular plan half as deep as house bungalow, full-width open-end front porch, symmetrical facade door+window either side of slightly projecting central bay with single window, 1-over-1 sash. Photo p.1 viewed (hip roof, porch, central bay). Front taken south to Center St (inference).

## Match decision

Nearest named 'Smithfield Library' 526 m2 at 30.3 m rejected (modern library, size contradicts small bungalow); reassigned to 108 m2 footprint 17.0 m west, size/form convergence, assumptive, identity_held.
Anchor = footprint ring vertex-mean (-111.83368625, 41.83677128),
never the NRHP point [-111.83347462399996, 41.83674324900005]. Footprint 108.0 m2,
dist 17.0 m, score 23.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.6 m. Bungalow hip from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Hip lowered/wider overhang, projecting central bay deepened, open-end porch (no rails, 6 piers/columns), side/rear rhythm. Identity reassignment still unproven.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000258 Smithfield Tithing Office (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held reassignment unproven; stays HELD.

Final scores: 3/3/3/4/2 = 3.00
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Reassignment 17.0 m from point after rejecting named modern library is size convergence only; central bay/porch piers weak, hip too steep.
footprintProblem: unsure-match
Fix instructions: Prove identity; lower wide-overhang hip, projecting central bay, open porch ends.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/2 = 3.30
Verdict: HELD
Largest discrepancy: Reassignment 17.0 m from point after rejecting named modern library remains size convergence only; central bay weak behind porch.
footprintProblem: unsure-match
Regression check: No regression: open-end porch, regular sash rhythm, low wide-overhang hip flatness/pitch correct; porch columns detached only as painter artifact at 225.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Form at bar but identity-held stays HELD, footprint <3.
