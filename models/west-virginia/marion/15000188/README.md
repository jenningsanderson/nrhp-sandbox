---
nrhp_ref: '15000188'
name: Dunbar School
state: west-virginia
county: marion
city: Fairmont
address: 103 High St.
gers_id: 7509758c-c9af-49b5-915c-0840205a6290
overture_version: 5
status: finished
held_reason: null
lon: -80.14664551999999
lat: 39.48679468
eave_height_m: 9.0
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000188
anchor:
  lon: -80.14664551999999
  lat: 39.48679468
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005e32e94a5f0954c0f7c4df9b4bbe43406844c428630954c04ac67b1f58be43403c855ca9670954c0ec6d8ece54be4340327381cb630954c09a6cf24a48be43405e32e94a5f0954c0f7c4df9b4bbe4340
  bbox:
  - -80.146952
  - 39.4865812
  - -80.1464412
  - 39.4870643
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

# 15000188 — Dunbar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: 1928 Dunbar School Colonial Revival buff brick Flemish Garden Wall, rectangular flat roof rolled asphalt 3 vents, stone watertable, projecting rectangular vestibule center fanlight stone surround balustrade top, large window above entry, 9/9 sash stone sills decorative brick lintels, gymnasium large openings 6 square windows, basement. Photos PDF small; text embedded photos labelled. Footprint 1223m2 rectangle 47x26m; model 2-story+basement flat block + vestibule.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/15000188-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 1223.5m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: photos small/text-embedded.
Anchor = footprint ring vertex-mean (-80.14664551999999, 39.48679468), never the NRHP point [-80.14668331799999, 39.48680717900004].
Footprint 1223.5 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 9.0 m, total 9.7 m. Basement+2 stories flat roof; Overture h7.03 low.
No Mapillary used. No self-judge; held pending independent judge.

## Stage-5 fix (held, awaiting re-judge)

Explicit projecting center vestibule with stone surround, arched entry, fanlight, corner piers, steps and balustrade on top; large arched window above entry; classroom 9/9 sash with stone sills/brick lintels differentiated from gymnasium end (six large square front openings + three end openings, dividing pilaster); dentiled cornice and three roof vents. Front read on the visible long face (orientation inference, labelled in sculpt.py).

`rounds/stage-5.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Stage-6 fix (held, awaiting re-judge)

Vestibule fanlight/balustrade made legible: solid stone panel that covered the entry replaced by a surround frame, fanlight given a stone ring, glass and spokes, balustrade rebuilt with top rails and balusters; 9/9 classroom sash meeting rails and gymnasium square-window mullion grids added; pale long-strip flat roof with parapet coping. Render is front-oblique (documented front faces away from the default camera; labelled in the render title).

`rounds/stage-6.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Judge reviews

# Judge review — 15000188 Dunbar School

Independent judge (did not sculpt this model). Render, README and sculpt.py
compared against cache-wv8 nomination Text/Photos (Section 7 and photo sheet).
Regression/detail pass included: window regularity, bay rhythm, and silhouette
details checked against NPS text/images; no complexity credited without evidence.

Scores: massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 3.5, footprint fit 3.0 (mean 2.80)

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 3.5, footprint fit 3.0 (mean 2.80)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean >=3.5, no category <3, footprint >=3)

## Findings

Buff-brick rectangular flat-roof massing and stone watertable are plausible and footprint is point-in, but the 47x26 m block is generic: projecting center vestibule with fanlight/stone surround/balustrade and large window above entry are not legible in render, 9/9 sash rhythm is sparse/regularised, and gymnasium large openings/six square windows are not distinguished. Colonial Revival entry feature is effectively missing.

**Largest fix:** Make vestibule/fanlight/balustrade and above-entry window explicit; differentiate classroom 9/9 bays from gymnasium openings.

Final scores: 3.0/2.5/2.0/3.5/3.0 = 2.80
Verdict: HELD
Largest discrepancy: see judge findings above.
footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Buff-brick flat-roof rectangular massing, center vestibule, large above-entry window and differentiated gymnasium openings match Section 7 (photos small/text-embedded in cache-wv8) on a point-in 1223.5 m2 footprint; feature legibility is the limiting factor. Candidate verified identical to `rounds/stage-5.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: projecting vestibule is present but its fanlight, stone surround and rooftop balustrade are barely legible, and classroom/gymnasium window shapes render irregularly.
footprintProblem: none

## Re-judge — stage 6 (independent, did not sculpt/fix)

Buff-brick flat-roof block with stone watertable, projecting center vestibule with round fanlight/stone surround/balustrade, large arched window above entry, regular classroom sash and differentiated gymnasium openings at left now match Section 7 on the point-in 1223.5 m2 footprint; roof vents present. Candidate verified identical to `rounds/stage-6.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Regression/detail pass: window regularity, bay rhythm and silhouette details checked; no complexity credited without evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: vestibule projection/balustrade still shallow and classroom/gymnasium glazing renders as flat dark panels.
footprintProblem: none
