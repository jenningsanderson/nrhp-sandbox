---
nrhp_ref: 82004189
name: Patton, Augustus B., House
state: utah
county: weber
city: Ogden
address: 1506 24th St.
gers_id: e3d5e530-2dac-4763-892a-8c78658f4d37
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.93975952
lat: 41.2226762
eave_height_m: 6.0
total_height_m: 11
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004189.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004189.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004189
anchor:
  lon: -111.93975952
  lat: 41.2226762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000059fb3bdb23fc5bc0b16d5166839c44409fb8d22126fc5bc069a7e672839c44402252d32e26fc5bc0492b63e87d9c4440a6f4a7e823fc5bc090f1cddb7d9c444059fb3bdb23fc5bc0b16d5166839c4440
  bbox:
  - -111.9398305
  - 41.2225909
  - -111.9396885
  - 41.2227615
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

# 82004189 — Patton, Augustus B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Augustus B. Patton House (1891): 2.5-story Shingle Style, frame sheathed roof-to-foundation in wood shingles, steeply pitched multi-planed east-west cross gable sweeping to first floor west, eaves close to walls, grouped windows, one-story veranda wrapping SW corner, three-part bays. Photo p.1 viewed (steep shingled gable, veranda, grouped windows).

## Match decision

Nearest 24.1 m, score 15.9, 217 m2 house-size; no name/address proof in candidates - assumptive identity, sculpted identity_held.
Anchor = footprint ring vertex-mean (-111.93975952, 41.22267620),
never the NRHP point [-111.94004058899998, 41.22253270900006]. Footprint 217.4 m2,
dist 24.1 m, score 15.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Candidates considered: [(15.9, 24.1, 217.4, None), (3.3, 36.7, 183.3, None), (0.0, 52.9, 202.9, None), (0.0, 45.3, 191.0, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wood wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 6.0 m, total 11 m. Eave 6.0 m, total 11 m from Section 7/photos scale vs footprint; Overture height 6.2203168869018555 floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: grouped windows (triples), three-part bay, veranda posts/rail + west wrap, darker shingle palette, per-floor windows, chimney capped. Identity still assumptive.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 82004189 — Patton, Augustus B., House

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Grouped windows and three-part bays weak, monotone brown shingle palette, veranda slab-like; identity assumptive (24.1 m, score 15.9, no name/address proof).
footprintProblem: unsure-match
Fix instructions: Prove identity; grouped window bays, veranda posts, shingle texture/colour variation roof-to-foundation.
Regression check: Steep cross-gable retained; openings irregular - regularity regression; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity assumptive (24.1 m, score 15.9, no name/address proof); monotone brown shingle palette and slab veranda roof vs Shingle Style photo.
footprintProblem: unsure-match
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Steep cross gable sweeping down, grouped triple windows, three-part bay and veranda with west wrap now read; bbox grew slightly vs stage 3. Identity unproven, stays HELD.
