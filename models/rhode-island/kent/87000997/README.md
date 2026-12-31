---
nrhp_ref: '87000997'
name: Briggs, Joseph, House--Coventry Town Farm
state: rhode-island
county: Kent
city: Coventry
address: Town Farm Rd.
gers_id: 8b85935f-f181-41a8-b53a-a06e75b6b027
overture_version: 4
status: finished
lon: -71.61472332
lat: 41.70841364
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000997
sculpt: sculpt.py
anchor:
  lon: -71.61472332
  lat: 41.70841364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000aaff626c57e751c02bfc19deacda44400f9df93056e751c0f55e2118acda44405d82f86555e751c05f37b6e8aeda44406239f87857e751c0c4109436b0da4440205ed72f58e751c0301576acadda4440d34ac6d658e751c0dda05115aeda44407916ce7f59e751c02b8c88bdabda44405cd5480158e751c0e4839ecdaada4440aaff626c57e751c02bfc19deacda4440
  bbox:
  - -71.6148376
  - 41.7083375
  - -71.6145873
  - 41.7085026
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ce5584a3-10fa-4059-a2ae-4a1535f0b721
  judge_agent: 4b26c7ad-2bae-4227-8160-356a2f4b1fab
  fix_agent: effee8a4-2df9-4189-899c-ff8f512ba226
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 87000997 — Briggs, Joseph, House--Coventry Town Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Coventry Town Farm ca.1790/1851: 2.5-story clapboard gable roof, main body rectangular five bays facing Town Farm Rd, 1.5-story gable ell rear (1851 Greek Revival, wide entablature cornice, corner pilasters, 6/6 first + short 3/3 second breaking entablature, entrances both sides 3-light transom, 3 small 3/3 at SE end), Greek-key cornice, splayed lintel caps, central entrance triangular pediment broken by semicircular fanlight, fluted pilasters dentils/modillions, 6/6 sash, rubblestone foundation. Photo ph-01 front+side: white clapboard, center chimney (rebuilt), 5 bays.

## Match decision

Chosen 8b85935f score37.6 dist2.4m area181.7, plan main SW block + rear ell NE converges. Rejected 81d16e49 (213.7m2 dist33.9 neighbour). Identity: confident/assumptive nearest, merged main+ell.
Chosen GERS 8b85935f-f181-41a8-b53a-a06e75b6b027 (Overture version 4, score 37.6,
dist 2.4m, area 181.7m2). Anchor = footprint ring vertex-mean
(-71.61472332, 41.70841364), never the NRHP point (-71.61476289699993, 41.70847118700004).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/ridge 8.6m 2.5 stories photo; Overture h4.91 under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text.

5. Stage-5 fix (judge HELD 3.30): rear ell subordinated to true 1.5-story profile (stepped eaves 3.9/3.6 m, ridges 5.6/5.2 m, footprint plan kept) with corner pilasters; main paired bays symmetrised about central door (u=-2.6); ell entrances with transoms and steps on both long facades; splayed lintel caps on main facade, dentil/Greek-key bracket bands on main and ell cornices; accent rubblestone grey-brown, glass dark. Regression check: main massing, centre chimney, pediment/fanlight and five-bay rhythm unchanged; windows regular. Candidate = rounds/stage-5.gltf, rebuilt exit 0 and rendered; awaiting re-judge.

## Judge reviews

# Judge review — 87000997 Briggs, Joseph, House--Coventry Town Farm

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-kent-6 (ph-01 exterior facing south; ph-02
caption), README, `sculpt.py`, and `judge-render.png` rendered from
`candidate.gltf` (= `rounds/stage-3.gltf`, md5 identical) with
`pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: The 1.5-story rear ell is modelled as a block larger in plan than the main house with a 7.0 m ridge, so it dominates the render, and its documented entrances are missing
footprintProblem: none

## Per-category justification

- Massing/roof 3/5: 2.5-story main block (u -6.7..1.5, v -8.5..0.1, eave
  6.0 m, ridge 8.6 m) with gable roof and centre chimney matches ph-01.
  Deduction: rear ell (u -3.1..8.3, v 0.0..9.4, eave 4.6 m, ridge 7.0 m) is
  11.4 x 9.4 m — larger in plan than the main house — and reads as a second
  full house in the render, not a subordinate 1.5-story ell.
- Openings/bays 3/5: Main facade has five bays (paired windows + central
  door) on both floors and three bays on each side wall; ell has four
  first-floor and four short upper windows on each long side and three small
  end windows, matching the documented 6/6 and short 3/3 rhythm. Deductions:
  main facade spacing about the door (u -2.6) is asymmetric (windows at
  -5.5, -4.0, 0.0, 1.0); ell entrances on both principal facades, with
  three-light transoms, are absent.
- Features 3/5: Triangular pediment (pyramid) broken by arched fanlight,
  pilaster strips, steps, centre chimney and entablature band on the ell are
  present. Deductions: Greek-key cornice and splayed lintel caps are only a
  plain band/absent; ell corner pilasters are absent; pediment dentils/
  modillions are not modelled.
- Materials/color 3.5/5: White clapboard, dark roof and brown-red chimney/
  foundation accent match ph-01 in value. Deduction: foundation band is a
  uniform brown, not rubblestone/ashlar.
- Footprint fit 4/5: Footprint (u -6.7..8.3, v -8.5..9.4, u at -23 deg) is
  decomposed almost exactly into main block + ell rectangles. The ell's
  dominance is a height/massing problem, not a plan-shape problem; identity
  is confident/assumptive-nearest with merged main+ell, as flagged.

## Identity assessment

Chosen footprint (score 37.6, 2.4 m) with main SW block + rear ell plan
converges with the text; rejected neighbour documented. No evidence of wrong
identity. Destroyed main barn is correctly not modelled.

## Regression/detail check

Stage 1 massing -> stage 2 openings/chimney -> stage 3 bands/pilasters/
pediment: no regression; windows stay regular rectangles. The asymmetric
facade spacing is a stage-2 placement defect, not stage-3 over-complication.
Silhouette: centre chimney correct, no spire/finial confusion.

## Concrete fix instructions (fix round)

1. Subordinate the ell: lower eave/ridge to a true 1.5-story profile and
   break its roof/walls so it reads as an ell, keeping the footprint plan.
2. Symmetrise main facade paired bays about the central door; add ell
   entrances with transoms on both long facades and corner pilasters.
3. Add splayed lintel caps and a Greek-key/dentil cornice band; recolour
   foundation to rubblestone grey.


## Re-judge — stage-5 (independent, did not sculpt)

Scored against prior JUDGE/README/`sculpt.py`, cache-kent-6 nomination
text/photos (84001880 text-only), `judge-render.png` (stage-3) and
`render.png` (stage-5; candidate.gltf md5 = rounds/stage-5.gltf).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category
order: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/4/4 = 3.70
Verdict: PASS
Largest discrepancy: Rear ell remains larger in plan than the main house with a largely blank end wall, despite its lowered 1.5-story profile
footprintProblem: none

Massing/roof 3.5: stepped ell eaves/ridges (3.9/3.6, 5.6/5.2 m) subordinate it in height; plan dominance remains. Openings 3.5: main paired bays symmetrised, ell entrances with transoms/steps on both long facades. Features 3.5: corner pilasters, splayed lintels, dentil/Greek-key bands, pediment/fanlight; ornament still band-like. Materials 4: white clapboard, dark roof, rubblestone grey-brown accent. Footprint 4: main+ell decomposition exact. Regression: no regression; centre chimney, pediment and regular windows retained.
