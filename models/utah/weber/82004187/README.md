---
nrhp_ref: 82004187
name: Eccles Building
state: utah
county: weber
city: Ogden
address: 385 24th St.
gers_id: 3b5049c2-3823-4448-a4d4-947a45452c6b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96995105
lat: 41.22251581
eave_height_m: 27
total_height_m: 28.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004187
  secondary: https://www.visitogden.com/things-to-do/self-guided-tours/historic-points-of-interest-in-downtown-ogden/
anchor:
  lon: -111.96995105
  lat: 41.22251581
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000059b043eb17fe5bc08f615ffc7e9c4440dc4944f817fe5bc0bbf2b4577a9c4440130ab6b615fe5bc0d93972497a9c44400eddec0f14fe5bc0df3e613f7a9c44405cc5877e12fe5bc0e54350357a9c4440bc2f1d2911fe5bc015c8ec2c7a9c444016dade1310fe5bc0d90b60257a9c44409340de0610fe5bc0423ae1ca7e9c444059b043eb17fe5bc08f615ffc7e9c4440
  bbox:
  - -111.970213
  - 41.2224776
  - -111.9697282
  - 41.2226253
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004187 — Eccles Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Eccles Building (1913): eight-story steel-frame Commercial Style, tripartite 2-story base + 5-story center + 1-story cap, heavy projecting cornice with cartouches/dentils/modillions, terra-cotta top lintels, Chicago windows (wide center + narrow sash), brick spandrels recessed behind piers. Photo p.1 viewed (8 stories, dense regular bays, columned base). Secondary: extant as Hampton Inn/Eccles Bank Building, 385 24th St.

## Match decision

Nearest 2.2 m, score 50.6, but candidate named 'First Security Bank building' with height 45 m/13 floors contradicting documented 8 stories - name/height mismatch flagged, model built to documented 8 stories on chosen trace; identity_held.
Anchor = footprint ring vertex-mean (-111.96995105, 41.22251581),
never the NRHP point [-111.97010657499999, 41.22264421400007]. Footprint 632.0 m2,
dist 2.2 m, score 50.6, sources ['OpenStreetMap'],
name First Security Bank building. Candidates considered: [(50.6, 2.2, 632.0, 'First Security Bank building'), (22.1, 17.9, 601.2, None), (5.5, 34.5, 3281.6, 'Weber Center'), (0.0, 61.7, 1198.6, 'Hampton Inn & Suites Ogden')].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 27 m, total 28.2 m. Eave 27 m, total 28.2 m from Section 7/photos scale vs footprint; Overture height 45.0 floors 13.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: tripartite base/center/cap materials, projecting cornice + dentil brackets, cartouche discs, Chicago windows retained. Could not prove identity from cache (trace named First Security Bank building, 45 m/13 floors vs documented 8-story Eccles) - stays HELD.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 82004187 — Eccles Building

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Trace is named 'First Security Bank building' at 45 m/13 floors vs documented 8-story Eccles Building - identity unproven in cache; heavy cornice/cartouches and tripartite base/cap weak.
footprintProblem: unsure-match
Fix instructions: Prove which building the trace is (address/name/height convergence) before pass; add projecting cornice and tripartite articulation.
Regression check: Regular Chicago-window bays improved stage2->3; identity risk unchanged; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: trace named 'First Security Bank building' at 45 m/13 floors vs documented 8-story Eccles Building; heavy cornice/cartouches weak, cream roof slab overhangs.
footprintProblem: unsure-match
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Eight-story tripartite massing, dense regular Chicago windows and dentil cornice read at all azimuths. Identity-held stays HELD unless match is proven.
