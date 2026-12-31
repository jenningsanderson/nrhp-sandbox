---
nrhp_ref: 82004188
name: Madison Elementary School
state: utah
county: weber
city: Ogden
address: 2418 Madison Ave.
gers_id: be138686-34dc-44e5-90f8-add8c649b2cc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.9613901
lat: 41.22179235
eave_height_m: 9.5
total_height_m: 13
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004188
anchor:
  lon: -111.9613901
  lat: 41.22179235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000000c3ecdc98bfd5bc0dd96c805679c44403a4668ba8dfd5bc0d791d90f679c4440b7c370bf8dfd5bc020a633e6649c4440ff13121f8efd5bc0dee4b7e8649c44407c911a248efd5bc0fd7964bd629c444082f5c99b8dfd5bc03f3be0ba629c44405e9214a28dfd5bc0c9586dfe5f9c444019969a9889fd5bc040a374e95f9c444084d6c39789fd5bc0586f7951609c44407315e69887fd5bc05e746847609c44403e75519987fd5bc0101fd8f15f9c444003d9a15085fd5bc08264f0e65f9c4440e57adb4c85fd5bc0bc48579f619c4440dba7e33183fd5bc0c24d4695619c44403ac7253383fd5bc087078321619c44400d897b2c7dfd5bc099165003619c44407ece93217dfd5bc0e42b26db659c4440c30c8d2782fd5bc0ea5e27f5659c4440824b112a82fd5bc04f2ad0dd649c444021ad31e884fd5bc032e312ec649c44408ced5ae784fd5bc08b709351659c44400307b47485fd5bc049af1754659c4440b008597185fd5bc01f2a32df669c44404fe042c387fd5bc042a4f0ea669c4440bb206cc287fd5bc04e661767679c4440ad1e8bc88bfd5bc0425c397b679c44400c3ecdc98bfd5bc0dd96c805679c4440
  bbox:
  - -111.9618006
  - 41.2216767
  - -111.9607624
  - 41.221908
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004188 — Madison Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Madison Elementary School: 2.5-story brick Victorian/Romanesque, broad hip+gable roof eaves close to wall, gabled wall dormer on facade, simulated corner buttresses, round-arch second-story windows with archivolts, transomed first-floor band, rusticated stone basement, 1914 projecting flat-roof front bay with four doors (tower removed), rear addition with square-top band windows, paneled brick band. Photo p.1 viewed (gabled facade left, flat bay center).

## Match decision

Named 'Madison Manor' (converted school) 4.6 m, score 49.9, margin 35.7, 1655 m2 long trace incl. additions; accepted, model follows long trace with front bay.
Anchor = footprint ring vertex-mean (-111.96139010, 41.22179235),
never the NRHP point [-111.96138270099999, 41.22163627100008]. Footprint 1654.9 m2,
dist 4.6 m, score 49.9, sources ['OpenStreetMap'],
name Madison Manor. Candidates considered: [(49.9, 4.6, 1654.9, 'Madison Manor'), (14.2, 25.8, 164.2, None), (12.9, 27.1, 212.2, None), (11.0, 29.0, 161.3, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 9.5 m, total 13 m. Eave 9.5 m, total 13 m from Section 7/photos scale vs footprint; Overture height None floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: documented west school block at full height (facade gable dormer, stepped buttresses, arched windows, 1914 flat-roof front bay with 4 doors), east addition modelled lower with flat single-slab roof and square windows - no longer an 86.7 m uniform bar; roof notch removed.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 82004188 — Madison Elementary School

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: 86.7 m long low bar from trace including additions; gabled wall dormer, simulated buttresses, round-arch windows and 1914 flat-roof front bay do not read vs compact 2.5-story photo; roof notch artifact.
footprintProblem: too-big
Fix instructions: Model documented school block (not full addition trace) with facade gable/dormer, arched windows, front bay; fix roof notch.
Regression check: Long-bar massing stage 1 was already wrong scale; later stages did not correct it; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 86.6 m long trace including additions still dominates: east addition bar overwhelms the compact 2.5-story school block, gabled wall dormer/buttresses/1914 front bay tiny vs photo.
footprintProblem: too-big
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: West block arched windows, front bay with doors and lower east addition with square windows are differentiated and roof notch is gone, but massing/footprint fit remain below bar.
