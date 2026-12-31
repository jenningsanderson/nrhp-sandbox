---
nrhp_ref: '72000116'
name: Stiles, Ezra, House
state: rhode-island
county: Newport
city: Newport
address: 14 Clarke St.
gers_id: 87b7ebaf-777e-449e-876f-786f72271929
overture_version: 4
status: held
lon: -71.3133448
lat: 41.4893201
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000116
sculpt: sculpt.py
anchor:
  lon: -71.3133448
  lat: 41.4893201
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000022437d810fd451c088653387a4be444034524a630fd451c0fb2c85f6a0be444069c4cc3e0fd451c0ba6b09f9a0be444040451f3d0fd451c0194630c4a0be4440a52435fe0ed451c0d2f58e64a0be444053e7f6370dd451c0a8a4f386a0be4440d064ff3c0dd451c078d89f1fa1be4440d6f6c0d80cd451c0b4942c27a1be4440f35487dc0cd451c0071dbe96a1be4440417fa1470cd451c095d7a5a1a1be44409494055d0cd451c059576023a4be444011548d5e0dd451c0f9201510a4be44408ed195630dd451c005114eb0a4be444022437d810fd451c088653387a4be4440
  bbox:
  - -71.3134464
  - 41.4892698
  - -71.3132495
  - 41.4894009
publishable: false
held_reason: provisional reassignment rejecting Murray Judicial Complex top; identity
  provisional
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: provisional reassignment rejecting Murray Judicial Complex top; identity
    provisional
  sculptor_agent: a753997f-7b9e-46a4-9582-151a08daebc6
  judge_agent: 2321ecea-901f-442d-87a0-90d776601296
  fix_agent: 01c58109-402c-4ab3-a186-e4e48cc5e03a
  rejudge_agent: d275482a-fa95-444a-ba6a-5ea784f80711
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000116 — Stiles, Ezra, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone (see report). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos.
**Stage-5 fix after independent judge (stage-3 3.5/3.5/3.5/2.5/3 = 3.20 HELD, unsure-match); awaiting re-judge, no new score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Large two-and-one-half-story five-bay gambrel-roofed house, four rooms each principal floor around two large interior brick chimneys; turned west to face Clarke St on new high brownstone foundation abutting sidewalk; original pegged window frames/moulded cornices, two pedimented front dormers; Greek Revival doorway in panelled recess with one-story flat-roofed portico on Doric columns, transom/sidelights, panelled corner pilasters; two-story clapboarded kitchen ell with brick end wall/interior chimney at rear; two-story bay windows from front rooms at either side.

## Match decision

Top Murray Judicial Complex 4d72af5e 33.1/6.9m area810 rejected as wrong named courthouse/merged. Reassigned 87b7ebaf v4 area196m2: east side of Clarke St directly across from Central Baptist Church (13-17 Clarke), place coordinates 41.489337,-71.313386 fall inside it, size/plan fit five-bay house plus rear ell. Provisional flagged.
Chosen GERS 87b7ebaf-777e-449e-876f-786f72271929 (Overture version 4).
Anchor = footprint ring vertex-mean (-71.31334481, 41.48932011), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented palette/texture in `sculpt.py`,
   panelized walls/roofs, openings proud; eave 6.8m / total 10.2m
   from documented storeys/form.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent re-judge after stage-5 fix.

## Stage-5 fix (judge stage-3: 3.5/3.5/3.5/2.5/3 = 3.20 HELD, unsure-match)

Repaletted: light near-white clapboard, high brownstone foundation and brick chimneys (roof-mat warm brown), no tan/black. Rear ell separated (lower eave/ridge, junction band) and fenestrated rear+sides; slit-window artefacts beside bay windows removed; gambrel break sharpened/symmetric with end profile walls; dormers enlarged/proud. Clapboard texture.
Panelized walls/roofs, openings proud, valid texture in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-5.gltf`, sha256 `5d0715425cdc2a3f7e39c0039e3e6b3547f6081a47adb6444c68bddaf31c2bd4` (exact hash verified).
Facade-facing z-buffer renders (cache-newport-6/judge/72000116-stage5-sheet.png)
were rendered from that exact candidate hash and compared with
Section 7/photos. Held, publishable false, awaiting independent re-judge.

## Stage-7 fix (independent re-judge of stage-5: 3.5/3.5/3.5/3.5/3 = 3.40 FAIL)

South ell gable end (u=0) fenestrated with explicit proud boxes (two bays x two floors + gable attic window; segment-offset windows there had fallen inside the wall plane and rendered blank), north gable attic added. Foundation given real depth/height, palette kept (near-white clapboard, brownstone roof-mat, brick chimneys): 1.45 m high and 0.20 m proud on gambrel ends/rear with deeper plinth, trim water-table and proud basement lights; ell foundation 1.18 m; front held to portico sill height. Chimneys lowered to 10.95/8.1 m. Unsure-match stands; GERS unchanged.
Panelized walls/roofs, openings proud, valid texture/colours in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-7.gltf`, sha256 `2e8b4fb7eff0668eea3468a342788136c42e50734177377af83ac8e0259ed28c` (exact hash verified, 0 degenerate tris).
Facade-facing z-buffer renders (cache-newport-6/stage7-renders/72000116-sheet.png:
S/N/E/W facades, isometrics, top) were rendered from that exact candidate
hash and compared with Section 7/photos and the judge sheets. Held,
publishable false, awaiting independent re-judge; no new score claimed.

## Judge reviews

# Judge review — 72000116 Stiles, Ezra, House

Independent critical judge (Newport tranche N6; did not sculpt these).
Scored against nomination Section 7 + Photos in cache-newport-6 and own
facade-facing z-buffer renders (cache-newport-6/judge/72000116-sheet.png (own z-buffer renders: from +z/-z/+x/-x facade-facing, two isometrics, top; +z=south, -z=north, +x=east, -x=west)), not the
sculptor's isometric rear-biased render. Candidate hash verified equal to
rounds/stage-3.gltf (sha256 match) before scoring; geometry unchanged.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/3.5/3.5/2.5/3 = 3.20
Verdict: HELD
Largest discrepancy: palette is wrong — tan walls, black foundation and black chimneys where the photo/Section 7 show light clapboard, high brownstone foundation and brick chimneys
footprintProblem: unsure-match

## Identity / match assessment

Provisional reassignment accepted as best available, not confirmed:
Murray Judicial Complex (named courthouse, 810 m2) correctly rejected.
I verified place coordinates 41.489337,-71.313386 fall inside chosen
87b7ebaf (196 m2), on the east side of Clarke St across from Central
Baptist Church as documented, and the plan fits a five-bay house plus
rear ell. No name/address on the footprint itself, so unsure-match and
unverified anchor stand.

## Per-category justification

- Massing/roof 3.5/5: 2.5-storey gambrel house (gambrel profile clear
  from the ends, weak from the facade), rear kitchen ell present but
  merged indistinguishably into the main mass; roof overhang shard at
  the rear.
- Openings/bays 3.5/5: west facade five bays with two-storey bay
  windows either side and two pedimented dormers, matching Section 7;
  narrow slit windows beside the bays look like artefacts. Rear only
  two bays, largely blank.
- Features 3.5/5: one-storey flat-roofed portico on columns with steps,
  sidelights and panelled recess reads well; corner pilasters faint.
- Materials/color 2.5/5: tan/beige walls vs light (near-white)
  clapboard in the SW exterior photo; foundation renders black vs
  documented high brownstone; chimneys black vs brick. This alone
  holds the model.
- Footprint fit 3/5: fills the reassigned footprint, facade west to
  Clarke St; capped for provisional identity.

## Fix list (next round, largest first)

1. Repalette: light clapboard, brownstone foundation, brick chimneys.
2. Separate the rear ell mass/roof from the main block; fenestrate rear.
3. Remove slit-window artefacts beside bays; sharpen gambrel break on
   the facade slope.

## Independent re-judge — stage-5 (stage-3 rematch Portsmouth)

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash (sha256 5d0715425cdc...).
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.40
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Identity remains provisional (no name/address on footprint, unsure-match) and the south gable end of the rear ell is still blank; brownstone foundation is a thin brown band rather than the documented high foundation, sharing one brown with roof and chimneys.
footprintProblem: unsure-match

- Candidate verified byte-identical to rounds/stage-5.gltf, sha256 5d0715425cdc... = README hash, different from stage-3; bbox 16.5x13.8 m, height 11.2 m (above README total 10.4 m), 0 degenerate tris.
- Own facade-facing z-buffer sheet cache-newport-6/rejudge-renders/72000116-sheet.png vs README Section 7/photo evidence.
- Palette fix verified: near-white clapboard walls (0.92,0.90,0.84), brown foundation band and brown brick chimneys, no tan/black. West five-bay facade with two-storey bay windows, two pedimented dormers, flat-roofed portico on columns with steps/sidelights all read; slit-window artefacts gone; gambrel profile clear from both ends.
- Rear ell now separated (lower eave/ridge, junction) and fenestrated east/north, but its south gable end is blank and foundation height is understated. Unsure-match caps footprint fit at 3.0.

## Independent re-judge — stage-7

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash (sha256 2e8b4fb7eff0...).
Re-judge scores: massing 3.5, openings 4.0, features 3.5, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Identity remains provisional (no name/address on footprint, unsure-match); the west portico and two-storey bay windows still read flat, foundation/roof/chimneys share one brown, and the main gambrel end walls are blank in the attic zone.
footprintProblem: unsure-match

- Candidate verified byte-identical to rounds/stage-7.gltf, sha256 2e8b4fb7eff0668eea3468a342788136c42e50734177377af83ac8e0259ed28c = README hash; bbox 16.6x14.5 m, height 10.9 m, 3034 tris, 0 degenerate tris.
- Own facade-facing z-buffer sheet cache-newport-6/rejudge7-renders/72000116-sheet.png (S/N/E/W + isos + top) vs README Section 7/photo evidence; no sculptor render relied on.
- Stage-7 fixes verified: south ell gable end now fenestrated two bays x two floors plus gable attic window (was blank), north gable attic window present, and the brownstone foundation now has real height/depth with proud basement lights on the gambrel ends/rear and a lower ell foundation — the documented high foundation reads, held to portico sill height at the front.
- West five-bay facade with two pedimented dormers, portico/steps/sidelights, separated lower rear ell and near-white clapboard all read; slit-window artefacts remain gone. Unsure-match caps footprint fit at 3.0 despite the pass.
