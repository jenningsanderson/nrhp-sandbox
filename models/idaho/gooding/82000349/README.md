---
nrhp_ref: '82000349'
name: Trinity Episcopal Church
state: idaho
county: gooding
city: Gooding
address: 7th and Idaho Sts.
gers_id: fb998c78-5a70-49ec-a497-e2e4e32c5a72
overture_version: 2
status: finished
held_reason: null
lon: -114.7137342
lat: 42.9383601
eave_height_m: 3.7
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000349
sculpt: sculpt.py
anchor:
  lon: -114.7137342
  lat: 42.9383601
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003ab187f6b1ad5cc0bc7a15191d7845403ab187f6b1ad5cc03a048e041a784540789961a3acad5cc06a882afc19784540789961a3acad5cc0fed137691a784540b4e55c8aabad5cc0fed137691a784540b4e55c8aabad5cc009185dde1c78454031d3f6afacad5cc009185dde1c78454031d3f6afacad5cc08bc22e8a1e7845402ac8cf46aead5cc05c3e92921e7845402ac8cf46aead5cc0ebfeb1101d7845403ab187f6b1ad5cc0bc7a15191d784540
  bbox:
  - -114.713987
  - 42.938293
  - -114.713595
  - 42.938433
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000349 — Trinity Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1909 T-shaped north-facing bungalow church: steepled nave + short east ell (1909), long west ell later, one story, low gables, square-shingle siding, battered uncoursed black lava-rock half-walls (west wing shingled to concrete foundation), outset stone porch with double doors up concrete steps, battered stone chimney with concrete hood right of nave, flared shingled half-story, exposed rafters/purlin gable framework, steeple far back with polygonal shingled drum, louvered vents, steep octagonal cap and cross, larger cross on front ridge, double-hung sash (9/9 in west wing, five-bay front). Photos viewed NNE and WSW.

## Match decision

Chosen 37229ac0 v2 score26.0 dist14.0m area707.9m2, nearest <=25m assumptive flagged; outline larger than church (merged/complex), church modelled at photo scale inside it. Rejected 9d7ba897 (Thompson Mortuary candidate, east) and 2a4d0faf/b11acafa blocks.
Anchor = footprint ring vertex-mean (-114.71249963333332, 42.937845525), never the NRHP point
(-114.71357405999998, 42.93832314900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0x16.0 m block on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.7 m / total 11.0 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.36, 0.3, 0.26, 1], roof [0.3, 0.26, 0.22, 1], accent [0.85, 0.82, 0.74, 1], texture shingle.
Gaps: Merged footprint placement approximate; ell lengths from photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix + re-root (2026-12-30)
Match-bug correction: re-rooted to corrected top candidate fb998c78 v2
(score 38.3, dist 1.7m, area 359.6m2); T-ish 31.9x15.5m outline verifies
(long west ell, central nave/porch north bump, short east ell) and the model
was re-laid-out to it. Accent now black lava rock: battered half-walls (nave +
east ell, stepped batter), stone porch and chimney in near-black; larger
front-ridge cross added; five-bay west front with 4th-bay door/overdoor and
regular south sash. Cap remains: ell/roof heights from photo proportion,
steeple position approximate within outline.

## Judge reviews

# Independent judge — 82000349

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/2/2 = 3.00
Verdict: HELD
Largest discrepancy: 707.9m2 merged/complex outline is much larger than the T-plan church modelled inside it; placement and ell lengths are approximate.
footprintProblem: merged

T-plan, low gables, octagonal steeple drum/cap/cross, stone porch and chimney are recognisable, but battered black lava-rock half-walls/porch/chimney are rendered in light accent (wrong colour), the larger front-ridge cross is missing, and five-bay/9-9 sash rhythm is only approximated.

## Independent re-judge — stage-5 (2026-12-30)

Independent judge (did not sculpt/fix). Rendered stage-3 vs stage-5
(pipeline/render_gltf_png.py; painter ordering obscures some openings, so
geometry/materials also read from sculpt.py) and compared against Section 7
text + Photos sheet in cache-tranche1-0 and corrected idaho-matches.json.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.
Regression check: black lava half-walls/porch/chimney and larger front-ridge cross fix prior defects, five-bay west front with 4th-bay door stays regular, long west/short east ells and octagonal steeple silhouette match photos; south sash count inferred.
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Outline is mostly rectangular rather than T-shaped, so nave/ell split and steeple position are layout inference; nave windows modelled arched though text says double-hung sash.
footprintProblem: none — 359.6m2 outline at 1.7m, score 38.3, north porch bump verifies placement; ell split not outline-verified
