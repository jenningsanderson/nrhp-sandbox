---
nrhp_ref: '76000674'
name: First Presbyterian Church
state: idaho
county: idaho
city: Kamiah
address: SE of Kamiah on U.S. 12
gers_id: 10a85593-e2c3-4db1-8020-123b5e1559d0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.006605025
lat: 46.204242825
eave_height_m: 4.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000674.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000674.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000674
sculpt: sculpt.py
anchor:
  lon: -116.006605025
  lat: 46.204242825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cada4bbf69005dc0b8a4b448241a47402d1e83ba6d005dc07bdcb75a271a4740f1a375af6e005dc0cfccddf8241a474058c0a9b46a005dc0a154b1e7211a4740cada4bbf69005dc0b8a4b448241a4740
  bbox:
  - -116.0067557
  - 46.2041597
  - -116.0064543
  - 46.204326
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000674 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf` (judge fix,
= candidate). No stage-4 (judge gate). Status held: below pass bar,
awaiting independent re-judge.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo (east and south facades) viewed: 1874 clapboard church, Greek Revival gable with return/pediment impression, Gothicized 1890 - lengthened windows with triangular transoms, centered double doorway with transom flanked by sash windows, four double-hung windows each side, three at rear, taller belfry on posts with pointed-arch openings and tall peak replacing portico, rear addition same style, basement entrance south side.

## Match decision

Chosen GERS 10a85593-e2c3-4db1-8020-123b5e1559d0 v2, score 22.2, dist 17.8 m, area 196.9 m2, Overture 2026-12-16.0. Nearest footprint 17.8 m (assumptive <=25 m), score 22.2; 21.4x9.2 m rectangle converging with church + rear addition; no other candidate within 400 m. Flagged unsure-match (assumptive).
Anchor = footprint ring vertex-mean (-116.006605025, 46.204242825), never the NRHP point
(-116.00659462699997, 46.204470453000056).
Footprint problem: unsure-match.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -29°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 4.8 m / total 7.4 m from nomination form,
documented dimensions and photo proportion.
Wall [0.86, 0.84, 0.78, 1], roof [0.3, 0.28, 0.26, 1], accent [0.09, 0.12, 0.16, 1], texture clapboard.
Gaps: Belfry/spire height from photo proportion, not overscaled; rear addition modelled lower at west end.

## Judge reviews

Independent judge (did not sculpt): scores massing/openings/features/
materials/footprint 3/4/3/4/2 = 3.20, verdict HELD (pass bar mean >= 3.5, none < 3,
footprint >= 3). Largest discrepancy: Belfry stages buried in the gable roof, spire proportions compressed, rear addition and south basement entrance under-modelled.
footprintProblem: unsure-match

## Stage 5 fix (2026-12-31)

Moved belfry forward of the front wall on grounded posts with its own porch roof, taller/narrower two-stage belfry and spire (total 12.6 m, photo proportion), raised rear addition, added documented south basement entrance with gabled entry. Assumptive match unchanged - held.
Regression check: documented opening counts/bay rhythm retained, plain
sash/arch openings (no X/star), no lettering/statue, all added geometry
grounded/seated, wall baseColorFactor documented colour (not beige).
Awaiting independent re-judge; no new scores claimed.

## Stage 6 fix (2026-12-31, after HELD stage-5 judge 3/3/3/4/2 = 3.00)

Main ridge corrected to 7.7 m (total 12.6 m is the spire tip, previously used as ridge, overstating pitch); belfry enlarged in both stages with larger pointed-arch openings on three faces, eave band and taller steep spire. Unsure-match footprint unchanged.
footprintProblem: unsure-match. Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.
