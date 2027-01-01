---
nrhp_ref: 82004191
name: Skeen, William D., House
state: utah
county: weber
city: Plain City
address: Address unknown at this time
gers_id: 89f2e8ce-9358-4f8b-b47b-0606adb58962
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -112.0865163
lat: 41.3045856
eave_height_m: 5.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004191
anchor:
  lon: -112.0865163
  lat: 41.3045856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002a15f99a8a055cc0d964e833fba644401af8f65388055cc0795caf44fba64440ea735a5c88055cc048707e1efea64440fb905ca38a055cc0a878b70dfea644402a15f99a8a055cc0d964e833fba64440
  bbox:
  - -112.0865868
  - 41.3045411
  - -112.0864458
  - 41.3046301
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004191 — Skeen, William D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

William D. Skeen House (c.1862): quartz/sandstone, 38x28 ft, three rooms wide x two deep, second story over front rooms only, roof extending back with continuous unbroken eave - New England saltbox long rear shed roof, five-bay facade (single windows outside rooms, paired windows+door center), Greek Revival cornice returns/frieze. Photos p.1 in cache; facade orientation assumed south (address unknown, labelled inference).

## Match decision

Nearest 13.0 m, score 27.0, 112 m2 vs documented 99 m2, 11.8x9.8 m vs 11.6x8.5 m size convergence; address unknown - assumptive identity, sculpted identity_held.
Anchor = footprint ring vertex-mean (-112.08651630, 41.30458560),
never the NRHP point [-112.08634896799998, 41.30447615000003]. Footprint 111.8 m2,
dist 13.0 m, score 27.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Candidates considered: [(27.0, 13.0, 111.8, None), (19.1, 20.9, 400.8, None), (11.9, 28.1, 49.3, None), (0.1, 39.9, 188.7, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 5.8 m, total 8.4 m. Eave 5.8 m, total 8.4 m from Section 7/photos scale vs footprint; Overture height 4.184313774108887 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: gable fins removed (saltbox-profile gable ends), grey quartz/sandstone palette, regular five-bay facade, cornice returns, chimney capped at 8.4 m. Identity/orientation still assumptive.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 82004191 — Skeen, William D., House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Gable ends sprout fin-like walls above roof (pipeline render confirms), windows X-shaped, tan palette vs grey quartz/sandstone photo; address unknown, facade orientation assumed, identity assumptive (13 m, score 27).
footprintProblem: unsure-match
Fix instructions: Prove identity/orientation; remove gable fins, regular five-bay facade, grey stone palette, saltbox rear roof with unbroken eave.
Regression check: Gable fins/X windows are stage-2/3 geometry regressions vs stage-1 massing; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity/orientation assumptive (address unknown, facade assumed south); cornice returns render as a detached floating rectangular frame above the roof at az135/225 — real geometry, confirmed in z-buffer renders, not painter artifact.
footprintProblem: unsure-match
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Saltbox profile with gable fins removed, grey quartz/sandstone palette and regular five-bay facade improved vs stage 3. Floating frame plus identity hold keep it HELD.
