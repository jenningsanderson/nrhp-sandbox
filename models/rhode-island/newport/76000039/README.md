---
nrhp_ref: '76000039'
name: Malbone
state: rhode-island
county: Newport
city: Newport
address: Malbone Rd.
gers_id: 7d739108-490a-409b-8bf3-5fd75fa13a02
overture_version: 2
status: finished
lon: -71.3099187
lat: 41.5050646
eave_height_m: 8.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000039
sculpt: sculpt.py
anchor:
  lon: -71.3099187
  lat: 41.5050646
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003f4fa84cd6d351c0ababa7fba5c04440037976f9d6d351c02e008dd2a5c04440c832b385d6d351c09bdc9497a1c04440347cb031d4d351c072153026a2c044406fc273a5d4d351c004392861a6c044401c3746fcd4d351c07b832f4ca6c044405766005ed5d351c09d7bb4dda9c04440b01ef7add6d351c0cda32c8da9c044403f4fa84cd6d351c0ababa7fba5c04440
  bbox:
  - -71.309996
  - 41.5049314
  - -71.3098263
  - 41.5051839
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8b075a58-4dd3-432c-b672-f881934a7d01
  judge_agent: e4972ab2-78fd-4f94-b085-f3a31f26e375
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000039 — Malbone

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256[:16] 7ac97b15405912ef), verified standalone
2026-12-31. Facade render `render.png` compared with nomination photos/text.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1848-49 A.J. Davis Gothic Revival 'Pointed Style' country house, vermiculated brownstone with smooth ashlar trim, facing east; 2.5-storey main block two rooms deep, 44 ft deep x 34 ft wide, gable-breaking-gable roof, two interior chimneys with triple tile pots; 1.5-storey north wing two bays, peaked gables over projecting bay units; east facade three widely spaced bays flanked by hexagonal corner towers, northern non-functional 2.5 storeys, larger southern stair tower windows three levels, protruding corner stones, crenellated caps; central double doors, arcaded porch with Gothic colonettes, semi-hexagonal wooden bay above with diamond-paned sash, circular four-part window in central gable; south garden side one-storey porch and wide two-storey semi-hexagonal bay; west rear one-storey trellis porch Tudor-arched trusses; heavy segmented arches first-storey windows, delicate labels second storey.

## Match decision

Chosen candidate score 120.0, point-in-footprint/polygon, area 253 m2; footprint is main block plus north wing (one of 3 contributing buildings, hence one-of-several; outbuildings excluded). Documented main block 44x34 ft matches footprint south block.
Chosen GERS 7d739108-490a-409b-8bf3-5fd75fa13a02 (Overture version 2, score 120.0, distance 0.0 m, area 252.7 m2).
Anchor = footprint ring vertex-mean (-71.30991874, 41.50506455), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Eave 8.0 m / gable total 11.6 m from documented 2.5 storeys; Overture height 7.5 m near eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 76000039 Malbone

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-76000039.png`
(az 0/90/180/270 + iso). Candidate sha256
7ac97b15405912efed0a8b339a886e39c647ae3f6fbb27cadf35553f7fc99134 = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 4.0/4.0/4.0/4.0/4.0 = 4.00
Verdict: PASS
Largest discrepancy: Arcaded porch/Gothic colonettes and gable-breaking-gable roof are simplified, and north-wing/rear walls are comparatively plain
footprintProblem: one-of-several

## Identity assessment

Identity certain: score 120 point-in, 253 m2 main block+north wing; one of 3 contributing buildings, outbuildings correctly excluded, footprint_problem one-of-several. Documented 44x34 ft main block matches south block.

## Per-category justification

- Massing/roof: 2.5-storey east-facing main block, 1.5-storey north wing with peaked bay gables, south bay/porch and west trellis porch read well; main roof large, gable-breaking-gable weak.
- Openings/bays: three widely spaced east bays, pointed/segmented windows, tower windows three levels south, circular central-gable window present; rhythm regular.
- Features: hexagonal crenellated corner towers, central double doors, semi-hexagonal bay above porch, south semi-hexagonal bay present; arcaded porch colonettes/diamond panes simplified to flat porch.
- Materials/color: explicit brownstone [0.48,0.36,0.30], roof [0.30,0.32,0.36], smooth ashlar trim [0.66,0.56,0.48] matches vermiculated brownstone/ashlar text.
- Footprint fit: main+wing follow footprint; excluded outbuildings flagged, no inflation.

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

None required for pass; largest discrepancy is a future improvement item.
