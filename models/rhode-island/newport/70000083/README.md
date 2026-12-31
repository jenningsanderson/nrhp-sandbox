---
nrhp_ref: '70000083'
name: Newport Casino
state: rhode-island
county: Newport
city: Newport
address: 194 Bellevue Ave.
gers_id: 0071892e-2425-4905-9848-1766100f2abf
overture_version: 3
status: finished
lon: -71.3079244
lat: 41.4827295
eave_height_m: 8.5
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000083
sculpt: sculpt.py
anchor:
  lon: -71.3079244
  lat: 41.4827295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002200000070010ddbbbd351c0db8f6f4ad4bd444011e2cad9bbd351c0b44d3b46c3bd44406709d748b7d351c0b439ce6dc2bd44408a558330b7d351c05bc0bae0c2bd4440409f6ddab1d351c08b4a8f4bc1bd444016c49b90b1d351c031557ab7c3bd444046031d52b1d351c030ab668cc5bd44405e45eb4db1d351c0c5984fb1c5bd4440458ab784b2d351c059e25c1ec6bd4440c896e5ebb2d351c096d86b30c3bd44408a97022db8d351c0b94cf2c8c4bd44404edb7525b8d351c0ef31a2fec4bd4440ad6a4947b9d351c0cb411a5fc5bd44408a213999b8d351c093d4f83bcabd44406c36a0efb8d351c06f884c54cabd444007cd53c2b8d351c07459f1b2cbbd444096fd0461b8d351c0b5487fd4cbbd4440193be125b8d351c068d94933ccbd4440a8debf1eb8d351c04a1cc3adccbd444096cff23cb8d351c0c11e1329cdbd4440cc2a6c06b8d351c02b5904b5cebd444019839895b7d351c013e92395cebd4440d8aa1386b7d351c031e82917cfbd44400ace2a7db2d351c08b1fbea7cdbd44402e31e076b2d351c0203bb9f0cdbd4440e1230791b1d351c0de1d19abcdbd4440ec8909c5b1d351c01be0dd25ccbd44403bcec87bb0d351c05c1723b7cbbd4440ac13e170b0d351c0af71a202ccbd4440ed783826b0d351c0672f3608cebd444064c33f11b0d351c02526039bcebd44404df73aa9afd351c0aeade98bcebd4440ee92dd71afd351c02a53cc41d0bd444070010ddbbbd351c0db8f6f4ad4bd4440
  bbox:
  - -71.3083408
  - 41.4824614
  - -71.3075833
  - 41.4830411
publishable: true
held_reason: null
footprint_problem: one-of-several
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
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: 2c620e82-e9ca-409a-a05d-8f71dac4b864
  rejudge_agent: 32f28bb2-020f-4c71-858e-b3d7596457fc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000083 — Newport Casino

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge fix), `stage-7.gltf` (re-judge fix; no stage-6, judge gate).
Stage-7 = candidate (sha256 93dc359336fa3c86), verified standalone
from the folder: rerunning `sculpt.py` reproduces `candidate.gltf`
byte-for-byte, palette included. Rendered facade-facing (az 0/90/180/270
plus iso 45/225) and compared with the nomination photos.
**Held, awaiting independent re-judge; no stage-7 score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1880 McKim, Mead & White: 'smooth brick piers of the first story, between which shops are set, the shingled upper story... corbels out beyond the plane of the piers'; 'side gables... subsidiary gables which corbel out further, and the center gable is hollowed by a deeply shadowed loggia from which a curving balcony projects'; 'courtyard surrounded by piazzas which curve out into an apsidal shape at the rear'; 'fat shingled tower... bright yellow clock face'. Later summary: street front 180x45ft, 9 bays, wings 185x25ft linked by 1-storey curved Horseshoe Piazza; green-shingled complex. Photos: two-storey arcaded piazza wing, lattice screen, theatre interiors.

## Match decision

REASSIGNED provisional: top candidate ce619d62 (score 120, point-in-footprint, 1646m2) REJECTED - it is the east theatre/court-tennis block across the courts where the NRHP parcel point falls, not the documented main building. Chosen named 'Newport Casino' 0071892e v3 score 53.9, dist 116.4m from parcel point, area 1752.6m2, polygon-overlap 0.96: its plan is the horseshoe - long Bellevue store-block front (west), two rear wings and apsidal piazza enclosing the courtyard, matching the documented 180ft front + wings. Identity by name+plan convergence, flagged provisional/complex.
Chosen GERS 0071892e-2425-4905-9848-1766100f2abf (Overture version 3, score 53.9, dist 116.4m, area 1752.6m2).
Anchor = footprint ring vertex-mean (-71.3079244, 41.4827295), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. Store block 2.5 storeys, centre gable 46ft/14m to ridge, clock tower about 60ft/18m (nomination-era description); Overture height absent on chosen footprint.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Stage 5 — judge fix

Independent judge on stage-3: 3.5/2.5/3/2.5/3.5 = 3.00, verdict HELD,
footprintProblem: one-of-several (theatre/court-tennis block not modelled). Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Courtyard wings rebuilt as open two-storey piazzas (columns, spandrels, balcony rails, arch voids on a recessed back wall) and the apsidal Horseshoe Piazza as an open colonnade arc, replacing solid blank walls; bright yellow clock faces with hands as a signature `clock` material; brick piers/ground storey separated from green shingle upper and darker roof; centre loggia deepened with lattice screens and curving balcony.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs, proud glazing, valid wall texture.
Reproducibility: `write_model` is called with `catch_value_error` +
`set_bm_root`, so its out-of-tree path-reporting crash no longer aborts
the run after writing and before the palette is applied; a rerun in the
folder reproduces the candidate exactly (sha256 d7654262eb2d7d12).
Facade renders: six-view facade/iso sheet rendered from the stage-5
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Stage 7 — re-judge fix

Independent re-judge on stage-5: 3.5/3.5/3/3/3.5 = 3.30, verdict HELD,
footprintProblem: one-of-several. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Yellow clock faces rebuilt as explicit proud discs (dark rim, bright yellow face, hands in front) on courtyard/north/south tower faces — the win/disc outward offset had buried the courtyard face inside the drum, so it read dark with a yellow sliver. Outer wing walls fenestrated/detail: panelized brick ground band, pale trim string/eave courses, wide arched ground openings and paired upper sash, all proud; courtyard face of the store block and outer Horseshoe Piazza elevation likewise fenestrated. Shingle wall, darker roof and pale piazza trim separated (was near-monotone green).
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs/openings (1.4m), explicit proud opening
panels on inner/recessed faces where the centroid-outward offset would
bury them, valid wall texture. Reproducibility: standalone rerun of
`sculpt.py` in the folder reproduces `candidate.gltf` byte-for-byte
(sha256 93dc359336fa3c86ee14b8b51256f8954ee2a92f3153948b324ad00e8bbfbc12); `rounds/stage-7.gltf` is that candidate.
Facade renders: six-view facade/iso sheet rendered from the stage-7
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 70000083 Newport Casino

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/70000083-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 3.5/2.5/3/2.5/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Courtyard piazzas render as solid blank green walls, not open two-storey arcades; clock face is brown, not documented bright yellow
footprintProblem: one-of-several

## Identity / match

REASSIGNED identity accepted: chosen named 'Newport Casino' 0071892e horseshoe plan (Bellevue store block + wings + apsidal piazza) is the documented main building; top candidate ce619d62 (120, 1646m2) is the east theatre/court-tennis block, correctly rejected and not modelled (one-of-several).

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: horseshoe courtyard, Bellevue block with subsidiary/centre gables and fat clock tower to 18m read correctly in iso; wings too solid/blocky.
- Openings: Bellevue shopfronts and upper windows regular; courtyard elevations almost blank vs photo two-storey arcaded piazza wing.
- Features: centre loggia/balcony hinted, lattice screen absent, apsidal piazza present as solid curved wall.
- Materials: uniform green wall+roof monotone; brick piers only as thin bands; yellow clock rendered brown trim. No blank materials (4-colour palette).
- Footprint: main complex rooted in named footprint, theatre block omitted by design.

## Fix list (next round)

1. Open up courtyard piazzas as arcades (columns/voids both storeys), fenestrate wing inner elevations.
2. Yellow clock face; differentiate brick piers / shingled upper / roof tones.
3. Add lattice screen / loggia depth at centre gable.

## Independent re-judge — stage-5

Independent critical re-judge (did not sculpt; depth-2). Own z-buffer
facade/iso renders (az 0/90/180/270, iso 45/225) from candidate.gltf in
cache-newport-4/rejudge5/70000083-rejudge5.jpg, scored vs nomination
Section 7 + photos. Candidate sha256 d7654262eb2d7d12 = rounds/stage-5.gltf
verified; in-folder temp-copy rerun of sculpt.py reproduced candidate
byte-for-byte, palette included (clock [0.98,0.78,0.08], brick present, no
blank materials). README stage-5 account matches the model. Pass bar:
mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3.5/3.5/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Yellow clock face still does not read face-on — az90 tower shows a dark disc with hands and only a yellow edge sliver, vs documented "bright yellow clock face"; courtyard outer wing walls remain blank solid green
footprintProblem: one-of-several

- Massing: horseshoe courtyard, Bellevue block, centre/subsidiary gables and fat clock tower read; some roof gable frames look hollow in iso.
- Openings: courtyard piazzas now genuinely open two-storey colonnades with recessed back wall and apsidal Horseshoe Piazza colonnade (iso 45/225), Bellevue shopfronts regular; outer wing elevations blank.
- Features: centre loggia/lattice/balcony hinted; clock present in geometry/palette but obscured/dark face-on.
- Materials: brick ground storey now separated from green shingle upper/roof, but wall/roof/trim greens still near-monotone.
- Footprint: main horseshoe complex in named footprint; east theatre/court-tennis block omitted (one-of-several, identity provisional as flagged).
Fix next: make yellow clock disc proud of its dark rim/hands on both faces; fenestrate outer wing walls; separate roof vs shingle tone.

## Independent re-judge — stage-7

Independent critical re-judge (did not sculpt; depth-2). Own per-pixel
z-buffer facade/iso renders (az 0/90/180/270 el6, iso 45/225 el28) from
candidate.gltf in cache-newport-4/rejudge7/70000083-rejudge7.jpg, scored
vs nomination Section 7 + photos. Candidate sha256
93dc359336fa3c86ee14b8b51256f8954ee2a92f3153948b324ad00e8bbfbc12 =
rounds/stage-7.gltf verified; cache-copy rerun of sculpt.py reproduced
candidate byte-for-byte. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Street facade (az270) subsidiary/centre gables flatten into the dark roof slab and the fat clock tower shows only its cap there, though the yellow clock now reads face-on from the courtyard (az90/180)
footprintProblem: one-of-several

- Massing: horseshoe courtyard, Bellevue store block, wings, apsidal piazza and clock tower read in iso; street gables weak/flattened.
- Openings: stage-7 fix verified — outer wing walls now fenestrated (brick ground band with wide arched openings, paired upper sash, az0/180), Bellevue shopfronts regular (az270), courtyard piazzas open two-storey colonnades.
- Features: stage-7 fix verified — bright yellow clock face with hands reads face-on az90 and az180 (was dark disc with yellow sliver); centre loggia/balcony and lattice screens present az270.
- Materials: brick ground storey, green shingle upper, darker roof, pale piazza trim and yellow clock now separated; no blank materials.
- Footprint: main horseshoe complex in named footprint; east theatre/court-tennis block omitted (one-of-several, identity provisional as flagged).
Fix next: raise street subsidiary/centre gables and tower bulge on the Bellevue face; none required for pass.
