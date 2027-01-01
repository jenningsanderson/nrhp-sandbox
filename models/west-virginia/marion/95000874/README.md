---
nrhp_ref: '95000874'
name: Jacobs--Hutchinson Block
state: west-virginia
county: marion
city: Fairmont
address: 201--209 Adams St.
gers_id: 821a9d92-a0e2-41de-8f63-5d8ba4289f70
overture_version: 2
status: finished
held_reason: null
lon: -80.143951425
lat: 39.4848222125
eave_height_m: 25.6
total_height_m: 26.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000874
anchor:
  lon: -80.143951425
  lat: 39.4848222125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000001ec76a4e390954c074df7bc910be43402a2d6d82390954c021b30ea210be4340ae2b6684370954c0ef13515d0abe434091a22996360954c0eef9ab110bbe434061c26856360954c012a27c410bbe4340bb809719360954c00ccb9f6f0bbe4340e5d76a6a340954c00b6943b40cbe4340f7b82528340954c0ed4f98e60cbe43408617e9ea330954c0e778bb140dbe4340b6847cd0330954c0db6edd280dbe4340d9fb9ea2340954c0bc6367c00fbe4340a39d899f350954c0dfd1b5e512be43407f51ddb7350954c0c7eb0b3213be43405a6f8a7d380954c045b7031a11be434084054191380954c04a18175811be43401ec76a4e390954c074df7bc910be4340
  bbox:
  - -80.1441351
  - 39.4846913
  - -80.1437875
  - 39.4849608
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000874 — Jacobs--Hutchinson Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: Jacobs-Hutchinson Block five-story + basement flat roof, 95ft Adams x 80ft Monroe x 84ft high (OCR 9E/SO), Roman pressed brick Euclid blue stone terra cotta cornice, 12? bays front Adams (text truncated 'bays') ten bays Monroe side, rusticated stone piers storefronts first floor, outer rusticated bays vs middle smooth, rectangular stone lintel/keystone windows, Roman arch 4th floor middle, rondele 5th outer, engaged columns 5th. Footprint 495m2; model 5-story flat block storefront.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/95000874-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 495.1m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: front bay count OCR-truncated, inferred 9.
Anchor = footprint ring vertex-mean (-80.143951425, 39.4848222125), never the NRHP point [-80.14399426899996, 39.48472130300007].
Footprint 495.1 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 25.6 m, total 26.4 m. 84ft = 25.6m per Section7.
No Mapillary used. No self-judge; held pending independent judge.

## Stage-5 fix (held, awaiting re-judge)

Adams front corrected to twelve bays (superseding the inferred nine; Monroe side ten bays retained), read as a corner with Adams/Monroe faces both modelled; rusticated outer three bays each side vs smooth middle six, Roman-arch fourth-floor middle six, Palladian-arch + rondele fifth-floor outer bays, engaged columns, stone lintels, rusticated storefront piers, terra-cotta cornice with brackets and central pediment.

`rounds/stage-5.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Stage-6 fix (held, awaiting re-judge)

Adams front features made legible: trim piers, stepped arch heads and keystones on the Roman-arch fourth-floor middle six; rondele stone rings with glass and Palladian piers on the fifth-floor outer bays; engaged columns enlarged with capitals/bases; pediment base cornice, medallion and acroteria; Monroe side storefront piers and lintels wrap the corner; pale long-strip flat roof with parapet coping. Render is front-oblique (Adams front faces away from the default camera; labelled in the render title).

`rounds/stage-6.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Judge reviews

# Judge review — 95000874 Jacobs--Hutchinson Block

Independent judge (did not sculpt this model). Render, README and sculpt.py
compared against cache-wv8 nomination Text/Photos (Section 7 and photo sheet).
Regression/detail pass included: window regularity, bay rhythm, and silhouette
details checked against NPS text/images; no complexity credited without evidence.

Scores: massing/roof 3.5, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.00)

Final scores: massing/roof 3.5, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.00)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean >=3.5, no category <3, footprint >=3)

## Findings

Five-story flat-roof brick block, storefront level and 84 ft height match, footprint point-in at 495.1 m2. However Section 7 in cache-wv8 clearly states twelve bays on Adams front and ten on Monroe side; model/README use inferred nine front bays, so front rhythm is wrong. Rusticated outer bays vs smooth middle six, Roman-arch fourth-floor middle windows, Palladian/rondele fifth-floor outer windows, engaged columns, terra-cotta cornice and central pediment are not differentiated.

**Largest fix:** Correct front to twelve bays; add rusticated/smooth bay distinction, arch/rondele windows, cornice and central pediment.

Final scores: 3.5/2.5/2.5/3.0/3.5 = 3.00
Verdict: HELD
Largest discrepancy: see judge findings above.
footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Five-story 84 ft brick block with twelve Adams / ten Monroe bays, rusticated storefront piers and terra-cotta cornice band matches Section 7/photo on the point-in 495.1 m2 footprint; upper-floor feature differentiation keeps it just below pass. Candidate verified identical to `rounds/stage-5.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Roman-arch fourth-floor, Palladian/rondele fifth-floor, engaged columns and central pediment are not legible on the twelve-bay Adams face in render, despite correct bay counts.
footprintProblem: none

## Re-judge — stage 6 (independent, did not sculpt/fix)

Five-story 84 ft flat-roof brick block, twelve Adams/ten Monroe bays, rusticated storefront piers, terra-cotta cornice, central pediment, fifth-floor rondele/engaged columns and differentiated upper windows now read against photo/Section 7 on the point-in 495.1 m2 footprint. Candidate verified identical to `rounds/stage-6.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Regression/detail pass: window regularity, bay rhythm and silhouette details checked; no complexity credited without evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: fourth-floor Roman arches and rusticated-vs-smooth bay distinction remain weak; glazing is oversized flat blue panels.
footprintProblem: none
