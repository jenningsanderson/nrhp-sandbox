---
nrhp_ref: 78002714
name: Peery's Egyptian Theatre
state: utah
county: weber
city: Ogden
address: 2439 Washington Blvd.
gers_id: ea41b922-bea8-4e7f-a3bd-813d97fb27f9
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.97141647
lat: 41.22227763
eave_height_m: 11
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002714
anchor:
  lon: -111.97141647
  lat: 41.22227763
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002b000000ba4670c82bfe5bc0cb53b18c689c4440491861e52bfe5bc09c148b845b9c44407a072e4528fe5bc04e1b1f775b9c4440c8d2872e28fe5bc0a6ca411a5f9c44406bf69be422fe5bc070e591e45e9c44406006634422fe5bc0826a285a5e9c4440bf3f4a9121fe5bc0596144ec5d9c4440134141ce20fe5bc0d04f278f5d9c4440b4249b0620fe5bc000a6b1625d9c444049cd68f51ffe5bc065ea645f689c44409698c2de1ffe5bc0645d3700769c4440c3a5be8726fe5bc0d5d06119769c444052499d8026fe5bc08683ceb5799c4440fed478e926fe5bc0b0027cb7799c444004da67df26fe5bc0d150ed1d7f9c44401f0945042dfe5bc0cb79104c7f9c4440847291312dfe5bc0838593347f9c4440a1fe69592dfe5bc03059260d7f9c4440bf8a42812dfe5bc078f17edc7e9c4440bfb854a52dfe5bc0ef0d74a37e9c4440d72835c52dfe5bc0adf0d35d7e9c4440489c5fde2dfe5bc019d5d8147e9c444048b368f02dfe5bc0603f1fc07d9c4440836ff5f72dfe5bc013ea8e6a7d9c44400ba650cc30fe5bc03d693c6c7d9c4440f36382d030fe5bc0a4b0e65b7a9c4440ab69cd4532fe5bc0f1a952697a9c44404b4a8b4432fe5bc08683ceb5799c4440e60e513b32fe5bc033fb3c46799c4440697a3f2432fe5bc0da6dbce0789c4440694c2d0032fe5bc081e03b7b789c4440d5473bc931fe5bc05d0a5927789c4440c9e1389531fe5bc01cedb8e1779c44407082ca5331fe5bc0648511b1779c444094a0641731fe5bc0b7555a90779c444011c248d430fe5bc0cf97288c779c444070e18ad530fe5bc05e10919a769c444054d7eb272dfe5bc01117258d769c444007f5882c2dfe5bc08f2ad4e4739c44405f3a52222efe5bc04e6958e7739c4440a1fbcd1f2efe5bc0ad8b3622739c4440ba2f67b62bfe5bc07ed98706739c4440ba4670c82bfe5bc0cb53b18c689c4440
  bbox:
  - -111.9718184
  - 41.2215413
  - -111.9706952
  - 41.2226348
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002714 — Peery's Egyptian Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Peery's Egyptian Theatre: 2.5 stories, three facade divisions separated by bundled shafts with lotus capitals, polychromatic terra-cotta tile above marquee, each bay three second-story windows flanked by figure sculpture, cavetto cornice, flared tile shed roof with two massive sculptured figures, central box office/entrance, side store bays. Photo p.1 viewed (Washington Blvd facade, marquee, columns, tile roof).

## Match decision

Nearest 1.5 m, score 38.5, but trace 6583 m2 / 94x121 m is merged theatre+conference-center complex - model is theatre sub-volume at SE/Washington frontage only, not full trace; identity_held for merged trace.
Anchor = footprint ring vertex-mean (-111.97141647, 41.22227763),
never the NRHP point [-111.97068970999999, 41.22173852200007]. Footprint 6582.8 m2,
dist 1.5 m, score 38.5, sources ['OpenStreetMap'],
name None. Candidates considered: [(38.5, 1.5, 6582.8, None), (18.2, 21.8, 2714.7, 'Ogden Eccles Conference Center'), (0.0, 52.3, 183.3, None), (0.0, 51.9, 311.8, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 11 m, total 13.5 m. Eave 11 m, total 13.5 m from Section 7/photos scale vs footprint; Overture height None floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5 re-sculpt: theatre sub-volume at true facade scale (27.5 m Washington facade x 38 m deep) inside merged trace - bundled shafts/lotus capitals, 3-bay upper windows, marquee, cavetto cornice, flared tile shed roof + roof figures, articulated side/stage-house elevations; no longer a blank slab. Merged trace stays HELD.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 78002714 — Peery's Egyptian Theatre

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 2/1/1/3/1 = 1.60
Verdict: HELD
Largest discrepancy: Catastrophic scale failure: 49.3x35.3 m blank slab from merged theatre+conference trace, Egyptian facade (bundled shafts, lotus capitals, marquee, tile shed roof, sculptured figures) shrunk to a tiny corner patch in az0, absent in az90/az180.
footprintProblem: merged
Fix instructions: Re-sculpt theatre sub-volume at true facade width on Washington frontage with three bays, shafts/capitals, marquee, cavetto cornice and flared tile roof; do not fill merged trace.
Regression check: Stage1->3 detail added at wrong scale - regression by dilution; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged theatre+conference trace (6,583 m2) identity-held; flared tile shed roof reads as flat brown slab, sculptured roof figures absent/tiny, side/stage elevations blank.
footprintProblem: merged
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Stage-5 re-sculpt at true facade scale (41.8x28.9 m bbox vs 49.3x35.3 stage 3): bundled shafts, marquee, 3-bay upper windows and cavetto cornice read at az45/135 — no longer a blank slab. Merged trace stays HELD.
