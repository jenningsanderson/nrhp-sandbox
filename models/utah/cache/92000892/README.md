---
nrhp_ref: 92000892
name: Zollinger, Ferdinand, Jr., House
state: utah
county: cache
city: Providence
address: 193 N. 100 East
gers_id: 7d6fc4f1-faf1-45ab-bb6b-01c83b8841c3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.81551285
lat: 41.7115271
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000892
anchor:
  lon: -111.81551285
  lat: 41.7115271
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bec6890a30f45bc0e5dcdc4e11db44407cee04fb2ff45bc0fb26a83c15db4440225514af32f45bc0d7dafb5415db4440632d99be32f45bc0c290306711db4440bec6890a30f45bc0e5dcdc4e11db4440
  bbox:
  - -111.8155972
  - 41.7114657
  - -111.8154285
  - 41.7115885
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000892 — Zollinger, Ferdinand, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1909 Colonial Revival house, 2 stories, ~4000 sq ft, cedar drop siding, wrap-around veranda 800 sq ft on 15 Doric columns 8 ft, central 7x7 ft balcony above veranda, 2 oak front doors, 4x6 ft 1st-floor windows with diamond leaded transoms, truncated hip roof with 3 gables, fishscale/half-cove shingled tympana, concrete foundation. Photo p.1 viewed (veranda, balcony, hip roof). Front taken east to 100 East (inference).

## Match decision

Nearest 10.1 m, score 29.9 (<34), margin 24.7; 182 m2 fits large house (veranda partly outside trace), assumptive, identity_held.
Anchor = footprint ring vertex-mean (-111.81551285, 41.7115271),
never the NRHP point [-111.81544865899997, 41.71167701300004]. Footprint 181.8 m2,
dist 10.1 m, score 29.9, sources ['OpenStreetMap'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 10.0 m. 2 stories + truncated hip from photo/text.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Veranda pulled inside trace with 15 columns, truncated hip + 3 gables, diamond-transom band, central balcony rails, rear/side rhythm both floors. Identity/veranda extent still unproven.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 92000892 Zollinger, Ferdinand, Jr., House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held; stays HELD.

Final scores: 4/3/3/4/2 = 3.20
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Identity unproven (10.1 m, score 29.9); veranda partly outside trace, truncated hip/3 gables and diamond transoms weak, rear blank.
footprintProblem: unsure-match
Fix instructions: Prove identity/veranda extent; 15 Doric columns, balcony, fishscale tympana.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 4/3.5/4/4/2 = 3.50
Verdict: HELD
Largest discrepancy: Identity/veranda extent unproven (10.1 m, score 29.9); diamond transoms/fishscale tympana simplified despite 15-column veranda, truncated hip/3 gables and balcony.
footprintProblem: unsure-match
Regression check: No regression: regular tall windows both floors, veranda/balcony silhouette, no floating columns beyond painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Mean at bar but identity-held stays HELD, footprint <3.
