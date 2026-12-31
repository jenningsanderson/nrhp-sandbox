---
nrhp_ref: '73000059'
name: Rosecliff
state: rhode-island
county: Newport
city: Newport
address: Bellevue Ave.
gers_id: f2a4c454-2195-47ff-acd0-95e52949307b
overture_version: 2
status: finished
lon: -71.3045916
lat: 41.4649451
eave_height_m: 10.6
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000059
sculpt: sculpt.py
anchor:
  lon: -71.3045916
  lat: 41.4649451
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000158035bd7ad351c0cb96f6178bbb444047dad7cb80d351c0e2a47a7c8cbb4440d6f0e31e81d351c0aef94c5189bb4440e9da72897ed351c0738577b988bb4440a7ff51407fd351c0ac4088bf81bb44402fac76a881d351c058fa754c82bb4440352493f881d351c012407b3f7fbb4440f4684f6e80d351c0486de2e47ebb4440d6389b8e80d351c0d88926ab7dbb4440d76f815f7ed351c0e409ce2a7dbb4440f59f353f7ed351c054ed89647ebb4440fcc401f47bd351c0ba707bdd7dbb4440ea2bfea57bd351c0e2b5a6d480bb444055aea6a17cd351c06b99b10d81bb4440bbec7ce47bd351c0ccfe8a4688bb4440bbd80f0c7bd351c07fd70c1588bb4440158035bd7ad351c0cb96f6178bbb4440
  bbox:
  - -71.3048078
  - 41.4647573
  - -71.3043664
  - 41.4652248
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a753997f-7b9e-46a4-9582-151a08daebc6
  judge_agent: 2321ecea-901f-442d-87a0-90d776601296
  fix_agent: 32319435-b1e6-4a1a-9906-a94bac06d8ef
  rejudge_agent: 33e82cf5-4dc1-41ff-80c8-f8f80441e0dd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000059 — Rosecliff

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone (see report). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos.
**Stage-5 fix after independent judge (stage-3 3.5/4/2.5/3/4 = 3.40 HELD, none); awaiting re-judge, no new score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- McKim Mead & White 1902-03 pleasure pavilion, white stone basement, H-shaped plan (cross-bar extended), two apparent storeys, servants penthouse concealed behind balustrade, white moulded terra-cotta facing like polished carved marble, black wrought-iron entrance marquise/lanterns/grilles; Grand Trianon-derived ground floor, subordinate attic-like second floor; west entrance front eleven bays indented five bays wide/three deep around garden court, five floor-length round-headed salon windows, three central shallow portico with four pairs fluted Ionic columns and putti plinths, other openings Ionic pilasters/swags; north/south H feet, south main entrance double plate-glass/iron doors under bracketed marquise; ocean front balustraded terrace indented one bay; end elevations eight bays, south two-storey stair projection with tall balconied window/cartouche; second-floor short casements centred above, Composite pilasters, eaves cornice and roof balustrade hiding penthouse/chimneys.

## Match decision

Chosen f2a4c454 v2 score33.9/23.4m area1013m2 name 'Rosecliff Mansion' name-sim 0.69; just under 34 bar but identity verified by name and H-shaped plan/footprint size. Confident by name/plan, flagged in held reason.
Chosen GERS f2a4c454-2195-47ff-acd0-95e52949307b (Overture version 2).
Anchor = footprint ring vertex-mean (-71.30459158, 41.46494512), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented palette/texture in `sculpt.py`,
   panelized walls/roofs, openings proud; eave 10.6m / total 12.2m
   from documented storeys/form.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent re-judge after stage-5 fix.

## Stage-5 fix (judge stage-3: 3.5/4/2.5/3/4 = 3.40 HELD, none)

White terra-cotta (ashlar texture, near-white wall/trim); Ionic colonnade reads: four pairs proud columns r=0.34 with plinths/capitals/deep entablature, proud pilasters with capital bands. Stone balustrade (rails+balusters) replaces thin railing on roof and terrace; penthouse lowered/inset behind balustrade, roof slab thinned/lightened. End elevations eight bays; south balcony + cartouche trace; inner court faces fenestrated.
Panelized walls/roofs, openings proud, valid texture in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-5.gltf`, sha256 `9466c410670670cb2fe58e7a455cb95b18e99a29444a3de735e1199110235d93` (exact hash verified).
Facade-facing z-buffer renders (cache-newport-6/judge/73000059-stage5-sheet.png)
were rendered from that exact candidate hash and compared with
Section 7/photos. Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 73000059 Rosecliff

Independent critical judge (Newport tranche N6; did not sculpt these).
Scored against nomination Section 7 + Photos in cache-newport-6 and own
facade-facing z-buffer renders (cache-newport-6/judge/73000059-sheet.png (own z-buffer renders: from +z/-z/+x/-x facade-facing, two isometrics, top; +z=south, -z=north, +x=east, -x=west)), not the
sculptor's isometric rear-biased render. Candidate hash verified equal to
rounds/stage-3.gltf (sha256 match) before scoring; geometry unchanged.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/4/2.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: the signature Ionic colonnade barely reads — white-on-grey columns/pilasters are nearly invisible on the west front, the roof balustrade is a thin railing, and the servants' penthouse sits as a prominent grey slab instead of being concealed behind the balustrade
footprintProblem: none

## Identity / match assessment

Confident by name/plan despite score 33.9 just under the 34 bar:
named 'Rosecliff Mansion' (name-sim 0.69), 1,026 m2 H-shaped footprint
(36.8x51.7 m bbox) matching the documented H-plan. The just-under-bar
score is a scoring artefact, not an identity doubt; none flag stands.

## Per-category justification

- Massing/roof 3.5/5: H-plan with indented west court and east terrace,
  two apparent storeys, flat roof; penthouse rectangle too prominent
  and roof slab too thick/grey.
- Openings/bays 4/5: floor-length round-headed salon windows, short
  second-floor casements centred above, eleven-bay west front and
  arched east terrace bays all read; end elevations sparse.
- Features 2.5/5: Ionic portico columns, pilasters/swags, balustrade
  and black marquise are present in geometry but do not read at model
  scale (see largest discrepancy); south stair projection tall window
  present, cartouche/balcony absent.
- Materials/color 3/5: grey-beige terra-cotta vs documented white
  moulded terra-cotta "like polished carved marble" in the west-front
  photo; black iron marquise correct.
- Footprint fit 4/5: model fills the named H footprint including court
  and terrace indents.

## Fix list (next round, largest first)

1. Whiten the terra-cotta and give Ionic columns/pilasters enough
   relief/contrast to read on the west front.
2. Replace railing with a stone balustrade and lower/conceal the
   penthouse behind it; thin the roof slab.
3. Fenestrate end elevations to eight bays; add south balcony/cartouche
   trace.

## Independent re-judge — stage-5 (stage-3 rematch Portsmouth)

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash (sha256 9466c4106706...).
Re-judge scores: massing 3.5, openings 4.0, features 3.0, materials 3.5, footprint 4.0, mean 3.60
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Ionic colonnade still barely reads white-on-white on the west front (columns are faint verticals between arched windows, putti plinths/swags absent) and the flat roof is a large plain grey slab in isometric/top views, though the penthouse is now concealed from facades; 88 degenerate tris remain.
footprintProblem: none

- Candidate verified byte-identical to rounds/stage-5.gltf, sha256 9466c4106706... = README hash, different from stage-3; bbox 34.4x58.5 m rotated frame, height 11.9 m = README total, 88 degenerate tris.
- Own facade-facing sheet cache-newport-6/rejudge-renders/73000059-sheet.png plus targeted z-buffer west/south facades (73000059-west-zbuf.png, 73000059-south-zbuf.png) vs README Section 7/photo evidence.
- Fixes verified: near-white terra-cotta walls/trim, stone balustrade (rails+balusters) reads on roof and terrace replacing thin railing, penthouse lowered/inset and not visible from west/south facades, end elevations fenestrated (north eight bays; south tall stair-projection window with balcony trace and cartouche disc), black marquise at south entrance, floor-length round-headed salon windows with short casements centred above, H-plan court/terrace indents.
- Colonnade relief/contrast remains the weak signature feature (3.0); pilasters faint. Named H-footprint fit 4.0, footprintProblem none.
