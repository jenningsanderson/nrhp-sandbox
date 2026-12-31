---
nrhp_ref: 07000078
name: Dumke, John F., and Lillia, House
state: utah
county: weber
city: Ogden
address: 1607 Kiesel Ave.
gers_id: 08c1a03f-9724-40fc-b25d-8c19ae3dc61a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.97197295
lat: 41.23850207
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000078
anchor:
  lon: -111.97197295
  lat: 41.23850207
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000080cddebe33fe5bc026ee6767879e44408ceec5bc33fe5bc02ba5677a899e444061ab5f4436fe5bc00759bb92899e44406de34f5436fe5bc0093d51c8849e4440809c306134fe5bc0217f1fc4849e4440c15dac5e34fe5bc0506d1569879e444080cddebe33fe5bc026ee6767879e4440
  bbox:
  - -111.972066
  - 41.2384267
  - -111.9719078
  - 41.2385734
publishable: false
footprint_problem: unsure-match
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

# 07000078 — Dumke, John F., and Lillia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Dumke House: brick/shingle Arts & Crafts bungalow, extended overhanging parasol roof with projecting rafters, long low shed dormer across east (primary) facade, prominent projecting gable at right of front facade over entrance porch, ridge parallel to street. Photo p.1 viewed (east front).

## Match decision

Nearest candidate 7.3 m, score 32.7, 181 m2 house-size, margin 14.4 over garage-size traces; assumptive identity (score <34) - sculpted identity_held.
Anchor = footprint ring vertex-mean (-111.97197295, 41.23850207),
never the NRHP point [-111.97213047299999, 41.238481043000036]. Footprint 180.7 m2,
dist 7.3 m, score 32.7, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Candidates considered: [(32.7, 7.3, 180.7, None), (18.3, 21.7, 19.2, None), (16.8, 23.2, 37.1, None), (13.6, 26.4, 66.0, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 3.6 m, total 6.8 m. Eave 3.6 m, total 6.8 m from Section 7/photos scale vs footprint; Overture height 4.869401454925537 floors 2.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: parasol roof lowered (ridge 6.3, chimney capped at stated 6.8 m total), explicit long shed dormer with 5 windows, projecting rafters all sides, porch pulled inside footprint, brick/shingle two-material walls. Identity still assumptive.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 07000078 — Dumke, John F., and Lillia, House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Parasol roof is overscaled (model height 9.3 m vs stated total 6.8 m; bbox 16.7x17.2 m on 181 m2 trace) and long shed dormer/rafters barely read; identity assumptive (score 32.7).
footprintProblem: unsure-match
Fix instructions: Prove identity first; lower roof to documented height, model shed dormer across east facade and projecting rafters, shrink overhang to footprint.
Regression check: Roof complexity grew stage1->3 without height control - silhouette regression; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity assumptive (score 32.7); parasol roof overhang now dominates the small house and projecting rafters/perforated detail barely read, though height is capped at documented 6.8 m.
footprintProblem: unsure-match
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Long shed dormer with regular windows, porch gable and brick/shingle two-material walls now read at az45/135; bbox shrank 16.7x17.2 to 14.4x16.5 m vs stage 3. No identity proof in cache, stays HELD.
