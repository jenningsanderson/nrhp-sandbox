---
nrhp_ref: 79002523
name: U.S. Post Office and Courthouse
state: utah
county: weber
city: Ogden
address: 298 W. 24th St.
gers_id: af98c1a4-4832-4126-9d5d-0765cb42baac
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.97379045
lat: 41.22311255
eave_height_m: 13.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002523.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002523.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002523
anchor:
  lon: -111.97379045
  lat: 41.22311255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000020f69dba4dfe5bc02667727b939c44401529835957fe5bc0c68c4bb0939c4440fdfdbd6f57fe5bc09b2cff6b8a9c444008cbd8d04dfe5bc0fb0626378a9c444020f69dba4dfe5bc02667727b939c4440
  bbox:
  - -111.9740867
  - 41.222968
  - -111.9734942
  - 41.2232571
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002523 — U.S. Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

US Post Office & Courthouse: three-story sandstone Classical Revival, originally square 5-bay, 1930 expansion west+north doubling size, central pedimented three-bay projection each facade with Corinthian columns (square east, round south), rusticated first floor entrances (three door pairs south), matching pedimented pavilion west. Photo p.1 viewed (SE corner, pediments, columns).

## Match decision

Point-in, score 90.0, 1537 m2, 49.6x32 m; accepted.
Anchor = footprint ring vertex-mean (-111.97379045, 41.22311255),
never the NRHP point [-111.97380984799997, 41.22297334000007]. Footprint 1537.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Candidates considered: [(90.0, 0.0, 1537.3, None), (1.1, 38.9, 1328.6, None), (0.0, 75.3, 521.9, None), (0.0, 61.5, 623.1, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 13.5 m, total 15.5 m. Eave 13.5 m, total 15.5 m from Section 7/photos scale vs footprint; Overture height 9.973983764648438 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: pediments raised above roofline on S/E/W/N pavilions, full-height columns (6 S/N, 4 E/W), rusticated base with grooves, regular windows, thin roof slab.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 79002523 — U.S. Post Office and Courthouse

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Pedimented three-bay projections and Corinthian columns - the Classical Revival identity - barely read under a dominant flat roof slab; windows are slits, rusticated first floor weak.
footprintProblem: none
Fix instructions: Raise pediments above roofline, full-height columns (square east/round south), regular windows, rusticated base with three door pairs.
Regression check: Massing retained stage1->3; feature pass never landed; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Pedimented three-bay projections barely rise above a dominant flat grey roof slab; Corinthian columns are thin sticks and windows sparse slits vs Classical Revival photo.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Full-height columns on all pavilions, rusticated grooved base, regular windows and sandstone palette present; point-in footprint. Identity detail below pass mean.
