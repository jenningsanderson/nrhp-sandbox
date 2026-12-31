---
nrhp_ref: 06001189
name: Bourne Mill
state: rhode-island
county: Newport
city: Tiverton
address: 844 State Ave.
gers_id: 36cb9d43-f12c-4b93-9b61-afc446a73751
overture_version: 2
status: held
publishable: false
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -71.1777413
lat: 41.6705892
eave_height_m: 18.5
total_height_m: 23.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001189.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001189.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001189
sculpt: sculpt.py
anchor:
  lon: -71.1777413
  lat: 41.6705892
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000021000000889d29745ecb51c09d9ca1b8e3d5444089d1730b5dcb51c098309a95edd54440c233a14962cb51c01adb6b41efd54440af7ac03c64cb51c087a8c29fe1d54440b41d537765cb51c0a4c16d6de1d544407fc2d9ad65cb51c034828debdfd54440c520b07268cb51c02e910bcee0d544400b992b836acb51c0e23e726bd2d5444078b7b24467cb51c0a7406667d1d544408a22a46e67cb51c02a53cc41d0d54440e92add5d67cb51c0904c874ecfd5444019c91ea166cb51c0dde9ce13cfd544406902452c62cb51c0c58d5bcccfd54440f78e1a1362cb51c0d82c978dced5444016c26a2c61cb51c085d21742ced544407b87dba161cb51c0c26c020ccbd544403b00e2ae5ecb51c0f8e12021cad5444058ffe7305fcb51c011a62897c6d54440fb928d075bcb51c0834d9d47c5d54440e46a64575acb51c0876ef607cad54440944be3175ecb51c0a453573ecbd54440b2648ee55dcb51c002284696ccd5444089d1730b5dcb51c04417d4b7ccd54440fa449e245dcb51c0d26f5f07ced5444078b471c45acb51c01a506f46cdd544409dd843fb58cb51c031957ec2d9d544401f9dbaf259cb51c085effd0ddad5444055f833bc59cb51c084bbb376dbd5444020b75f3e59cb51c0f52ede8fdbd54440bad7497d59cb51c0b894f3c5ded5444047ae9b525ecb51c0f84f3750e0d54440e2e82add5dcb51c0bbb54c86e3d54440889d29745ecb51c09d9ca1b8e3d54440
  bbox:
  - -71.178376
  - 41.670083
  - -71.177306
  - 41.671364
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b04b3bdb-e7d9-4237-a66d-e180ca5172ad
  judge_agent: e77d93d8-257a-44bc-a41c-351054b54efb
  fix_agent: 0864c462-2d86-40a1-aa2b-d5affeea4682
  rejudge_agent: 426f3d47-26ce-4344-b6e0-2c12cafda43e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001189 — Bourne Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate
(sha256 `43fd2ba36195c232d175122c4547b8b943d18ca2e79b7048b22f664729fabe7e`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0, 2026-12-31) and by hash
equality with `rounds/stage-3.gltf`. Facade-facing renders checked against
nomination text/photos; blank walls and glazing fixed before finishing.
**Stage-5 fix sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

Main Building 1 (1881): "five-story, 345 × 80 ft", coursed quarry-faced ashlar granite, shallow gable roof, five-storey central tower with double wood freight doors at each floor, ornate front staircase, original mansard/clock tower cap collapsed, classical-capital detailing at tower cornice, wood 12/12 double-hung windows in rectangular openings with granite lintels/sills. Building 2 east ell: four-storey granite perpendicular wing with matching 12/12 windows. The 23-building complex is not modelled whole; main building plus east ell only.

## Match decision

Top candidate 36cb9d43-f12c-4b93-9b61-afc446a73751, Overture v2, score 68.2, dist 1.8 m, area 6,532.2 m², polygon-overlap — the merged mill complex. Identity confident; footprint_problem too-big/one-of-several. Documented 105 × 24.4 m main building is inset centred-west in the merged footprint at documented size; exact position within the complex is approximate and flagged.
Anchor = footprint ring vertex-mean (-71.1777413, 41.6705892), never the NRHP point.

## Sculpt notes

Five-storey granite block 105 × 24.4 m, shallow gable roof, projecting central tower with stacked double freight doors and capital cornice band, regular 12/12 dark window grid (14 bays × 5 floors, both long faces), granite string courses, four-storey east ell. Heights: main eave 18.5 m, ridge 21 m, tower 23.5 m; ell eave 15 m (Overture h9.55 is a complex average, rejected for the main building). Panelization 1.8 m for the long walls.
Explicit documented `baseColorFactor` on every material (wall/roof/accent/
trim) verified in the glTF; long walls/roofs/gables panelized (~0.6–1.8 m);
opening planes proud of walls; subdivided glazing as coherent dark grids;
signature features at documented scale. Unseen elevations follow the
documented rhythm; fine ornament is bands/blocks. Held, publishable false.

## Stage-5 fix (after independent stage-3 judge mean 3.30, held)

12/12 windows enlarged from narrow slits (1.5x2.3m, 7.1m bays) to documented mill scale 1.7x2.7m at 4.4m bay rhythm (24-bay front, granite lintel/sill trim surrounds, ell matched); central tower projected 2.5m -> 4.6m west of main face, 10m wide, freight doors 3.1m, ornate front staircase (6 broad treads) with stepped balustrade cheeks added at documented scale; roof lightened, base granite_dark. NO monitor on main (correct: monitor was weave-shed Building 5, collapsed) and NO mansard clock cap (collapsed) - deliberately not added, flat cap only. Too-big merged-footprint flag kept, no GERS/footprint/anchor change.
Explicit documented `baseColorFactor` on every material including extra
documented materials, panelized walls/openings, proud openings, subdivided
glazing grids, valid texture kind. Candidate = `rounds/stage-5.gltf`
(sha256 `ddd2c8c026d2bbcb9db668bd4b501825a60449a03706e4f263d29c4e258292fe`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality.
Facade render `render.png` checked (az 0/90/180/270; Bourne az270 west front
plus numeric checks due to render load). Held, publishable false.

## Judge reviews

# Judge review — 06001189 Bourne Mill (Newport tranche N1, independent judge, stage-3)

Independent depth-2 judge; did not sculpt this model. Candidate hash verified
equal to rounds/stage-3.gltf (md5 match) before judging. Own facade-facing
z-buffer renders at az 0/90/180/270 in cache-newport-1/judge-renders/judge-06001189.png,
checked against README, nomination Section 7 text and digitized photos where present.

## Final scores
- massing: 4.0
- openings: 3.0
- features: 3.5
- materials: 3.5
- footprint: 2.5
- mean: 3.30

## Verdict
fail

## Largest discrepancy
Footprint fit: main block position inside merged too-big footprint is approximate; 12/12 mill windows render as narrow slits, far below documented fenestration scale.

## footprintProblem
too-big

## Identity
Confident complex identity (68.2, merged 6,532 m2, 23 buildings) but documented 345x80 ft main building is inset centred-west at documented size with position within complex approximate — inset documented in README, not surveyed.

## Justification
Five-storey granite block, shallow gable, central tower with stacked freight doors and capital band, 4-storey east ell all present. No monitor on main block is CORRECT (monitor was on weave shed Building 5, collapsed) and no mansard clock cap is correct (collapsed). Roof reads as thick dark slab; tower projection/staircase understated. No shards; ell junction awkward in az90.

## Fix list
- Enlarge windows to true 12/12 mill scale with granite lintels/sills
- Project central tower further, add ornate front staircase
- Anchor main-block position to complex plan/imagery; keep too-big flag

## Independent re-judge — stage-5

Independent depth-2 re-judge; did not sculpt/fix this model. Candidate verified
equal to rounds/stage-5.gltf, sha256 prefix ddd2c8c0. Own facade-facing
renders az0/90/180/270 in cache-newport-1/judge-renders/rejudge5-06001189.png
(stage-3 comparison rejudge5-06001189-stage3.png), checked against JUDGE history,
README, nomination Section 7 and cached photos where digitized. Regression
check vs stage-3 included.

### Re-judge scores
- massing: 4.0
- openings: 4.0
- features: 3.5
- materials: 3.5
- footprint: 2.5
- mean: 3.50

### Verdict
HELD

Pass bar mean>=3.5, none<3, footprint>=3 not met: footprint 2.5 < 3.

### Largest discrepancy
Merged too-big footprint: documented main block inset centred-west with position within 23-building complex approximate; roof still reads as thick grey slab and east-face centre bay band is blank.

### footprintProblem
too-big

### Identity
Confident complex identity (68.2, merged 6,532 m2, 23 buildings) but main-block position inside merged footprint approximate, unchanged; too-big flag valid.

### Justification
Own az0/90/180/270 renders (rejudge5-06001189.png, crop az270 west front) vs stage-3: windows now true mill scale 1.7x2.7 m at 4.4 m rhythm, regular 24-bay x 5-floor grid with granite lintel/sill surrounds, no longer narrow slits; central tower projected 4.6 m, 10 m wide, stacked 3.1 m freight doors and front staircase with balustrade cheeks visible at base; ell matched. No monitor on main block is CORRECT (weave-shed Building 5, collapsed) and no mansard/clock cap is correct (collapsed), flat cap only. No regression vs stage-3; fenestration regularity improved.

### Fix list
- Anchor main-block position to complex plan/imagery; keep too-big flag
- Thin/lighten roof slab reading; fenestrate or justify blank east-face centre band
