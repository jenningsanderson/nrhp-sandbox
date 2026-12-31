---
nrhp_ref: 79002521
name: Maguire, Don, Duplex
state: utah
county: weber
city: Ogden
address: 549-551 25th St.
gers_id: b3308c21-a28e-46d8-8d06-72c8061bcbde
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.96301569
lat: 41.22016421
eave_height_m: 7.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002521
anchor:
  lon: -111.96301569
  lat: 41.22016421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000025f14d2ea1fd5bc078c4d78d2d9c44401e5f8c92a1fd5bc0cbc232912d9c44408a9fb591a1fd5bc0dd2d24bb2d9c4440b9686dbfa1fd5bc006add1bc2d9c44408fe9bfbda1fd5bc0656d533c2e9c444060200890a1fd5bc03ceea53a2e9c44404ee3288aa1fd5bc06ac82e07309c4440c02bddb8a0fd5bc0598b4f01309c44403171f5ada0fd5bc0e667d949339c4440ad133c2aa3fd5bc0459e245d339c44401e705d31a3fd5bc03bd400ef2e9c4440b22f3432a3fd5bc0ee7e70992e9c44407d8f9f32a3fd5bc0f4273b472e9c4440243031f1a2fd5bc05f6864462e9c4440834f73f2a2fd5bc0d7fa22a12d9c4440b3bc06d8a2fd5bc0d7fa22a12d9c44403c5bf6daa2fd5bc0259ea2d92b9c444060200890a1fd5bc07ea1ecd22b9c4440cb60318fa1fd5bc0b4869c082c9c44406ccec133a1fd5bc0f54718062c9c444025f14d2ea1fd5bc078c4d78d2d9c4440
  bbox:
  - -111.9630858
  - 41.2200874
  - -111.9629321
  - 41.2203175
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002521 — Maguire, Don, Duplex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Don Maguire Duplex: 2.5-story bilaterally symmetrical duplex, two extended front wings with front porch between, red sandstone foundation, red brick, rusticated stone arch/belt courses, large front picture windows, fancy turned porch posts/spindles/brackets, truncated hip roof with gabled/hipped extensions, four corbeled brick chimneys, dormers. Photo p.1 viewed (north front).

## Match decision

Nearest 4.9 m, score 35.1, margin 6.4, 254 m2; accepted.
Anchor = footprint ring vertex-mean (-111.96301569, 41.22016421),
never the NRHP point [-111.96303423299997, 41.22036139700003]. Footprint 253.9 m2,
dist 4.9 m, score 35.1, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Candidates considered: [(35.1, 4.9, 253.9, None), (28.7, 11.3, 145.2, None), (18.4, 21.6, 273.3, None), (12.5, 27.5, 187.0, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 7.2 m, total 10.2 m. Eave 7.2 m, total 10.2 m from Section 7/photos scale vs footprint; Overture height 6.25412654876709 floors 2.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: bilateral symmetry enforced, twin wings with pediments, picture windows, central porch posts/rail, front+rear dormers, per-floor side windows, chimneys capped at 10.2 m.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 79002521 — Maguire, Don, Duplex

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Bilateral duplex symmetry, twin front wings with porch between, picture windows and dormers do not read; windows are tall irregular slits (four chimneys and truncated hip are correct).
footprintProblem: none
Fix instructions: Rebuild symmetrical front wings/central porch, regular picture windows, dormers, rusticated arch/belt courses.
Regression check: Chimneys/roof retained; stage-2 slits regress window regularity; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Truncated hip roof reads as stacked flat slabs and four corbeled chimneys are capped flush/invisible; twin front wings, central porch and dormers read weakly vs bilaterally symmetrical duplex photo.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Picture windows, pedimented wings, porch posts/rail and per-floor side windows present; footprint match accepted. Roof/chimney regression vs documented form keeps it HELD.
