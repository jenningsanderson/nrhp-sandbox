---
nrhp_ref: 83004044
name: Markham House
state: new-hampshire
county: cheshire
city: Dublin
address: Snow Hill Rd.
gers_id: 5ae5a124-896c-4455-a5cf-85914882ccd4
overture_version: 4
status: held
lon: -72.06768828
lat: 42.90257899
eave_height_m: 7.6
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004044
sculpt: sculpt.py
anchor:
  lon: -72.06768828
  lat: 42.90257899
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002f7a5d75530452c0644f4c288e7345401b03fc64560452c0fef96cd38e73454033422e27570452c0ea8dffa787734540febedaac550452c09d386f5287734540b6549401560452c0b686ad3484734540d52bc0d2540452c00a29e4ef83734540465acfb5540452c092205c01857345409f77befa530452c0ecf593d684734540a01b9ab2530452c0ea5fed8387734540db615d26540452c08552c59e877345402f7a5d75530452c0644f4c288e734540
  bbox:
  - -72.0678194
  - 42.9024639
  - -72.0675939
  - 42.9027962
publishable: false
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-6): Chosen 5ae5a124 v4 score7.2 dist32.8m
  area449.9m2 complex outline 17.1x35.1m; 25-50m WITH convergence: only large building
  near point (next 77.5m 91.7m2 = described small southern outbuilding, rejected as
  main house; 287m candidate rejected), size/complexity... footprint fit 2 (JUDGE,
  mean 2.80 HELD)'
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
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-6): Chosen 5ae5a124 v4 score7.2
    dist32.8m area449.9m2 complex outline 17.1x35.1m; 25-50m WITH convergence: only
    large building near point (next 77.5m 91.7m2 = described small southern outbuilding,
    rejected as main house; 287m candidate rejected), size/complexity... footprint
    fit 2 (JUDGE, mean 2.80 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004044 — Markham House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1898 Shepley, Rutan & Coolidge large 3-story red gambrel-roof summer cottage, gambrel forming first-floor porches, shingle exterior, Georgian details 12/12 windows, porch columns, chimneys, long 2nd-floor shed dormer linking gabled windows, low small-paned 3rd-floor shed dormers, 1-story service wing west, terrace west over Dublin Lake, small gabled outbuilding south. Photo 1 viewed: dark red shingle, gambrel massing, porch under gambrel, dormers, tall chimney.

## Match decision

Chosen 5ae5a124 v4 score7.2 dist32.8m area449.9m2 complex outline 17.1x35.1m; 25-50m WITH convergence: only large building near point (next 77.5m 91.7m2 = described small southern outbuilding, rejected as main house; 287m candidate rejected), size/complexity matches large 3-story cottage+service wing. Assumptive identity_held.
Anchor = footprint ring vertex-mean (-72.06768828, 42.90257899), never the NRHP point [-72.06780271799994, 42.903092042000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands, porch columns/deck, shutters/steps as documented.

Eave/gambrel break 7.6m/total 12.2m main (wing 5.6/8.6m) from 3-story form + photo; chimneys to 13.2m. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.40): gambrel rebuilt over first-floor porch (steep lower slope from porch columns, break 7.6m, shallow upper gable to 11.9m, gambrel-profile ends, porch deck/rail), service wing cut from huge 2-storey block to subordinate 1-storey (eave 3.1/ridge 5.0m), regular 12/12 rhythm, brick chimneys. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004044 Markham House
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 1-story west service wing modelled as huge 2-story gabled block and gambrel/porch massing is rectangular; rebuild gambrel over porch with subordinate service wing.
footprintProblem: complex
Text/photo: large 3-story red shingle gambrel cottage, gambrel forming first-floor porches, long 2nd-floor shed dormer, low 3rd-floor dormers, 1-story west service wing. Render is a tall rectangular block with applied gambrel slopes, porch columns outside the wall line, and a dominant gabled south/service block. Dormer/window rhythm is sparse and irregular versus 12/12 Georgian detail. 32.8m, score 7.2, 449.9m2 complex footprint: identity and footprint fit both weak.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 20.5m-long gambrel main block and weak 32.8m identity; long shed-dormer box protrudes through gambrel slope.
footprintProblem: complex
Gambrel rebuilt over first-floor porch with profiled ends, deck/columns/rail, and service wing cut to subordinate 1 storey — major massing improvement, regular 12/12 rhythm in code. Visible porch facade still reads blank under dominant slope and dormer complexity is not cleanly integrated. Improvement from prior 2.40, still held on footprint/identity 2.
