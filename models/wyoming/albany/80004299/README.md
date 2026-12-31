---
nrhp_ref: '80004299'
name: John D. Conley House
state: wyoming
county: Albany
city: Laramie
address: 718 Ivinson St.
gers_id: 11a32be8-5002-4b59-b436-3b47dc3121fa
status: held
lon: -105.5877819
lat: 41.31141955
eave_height_m: 6.3
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004299
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprintProblem: none
sculpt: sculpt.py
anchor:
  lon: -105.5877819
  lat: 41.31141955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 0103000000010000000500000080d591239d655ac00b09185ddea7444055c3d9089f655ac05e6397a8dea74440a301614c9f655ac0ba8cf6d3daa74440cd1319679d655ac067327788daa7444080d591239d655ac00b09185ddea74440
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 80004299 - John D. Conley House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5 exactly, candidate ==
`rounds/stage-5.gltf`, byte-identical). Rounds in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement,
texture + wall colour from stage 3), `stage-5.gltf` (judge fixes). Rendered `render.png`. No generic
generator, no photo textures, no Overpass. Index/county README are the
coordinator's; not touched here. Status: **HELD at stage 3, stage-5 fixes applied, PENDING RE-JUDGE**.

## Evidence

Nomination Section 7 + Photos 1-6 viewed: two-storey Victorian wood frame 31x45 ft, clapboard 1st storey, decorative shingle 2nd, half-timbered attic gables with windows, full-width front porch, side + back porches, carved front door with transom, 9/1 windows 26x76 in repeated smaller above, two chimneys, master over bay.

## Match decision

Point-in-footprint 11a32be8 (9.7x13.0 m, 127 m2, score 90) accepted - matches 31x45 ft (9.4x13.7 m). Named 'John D. Conley House' footprint 85f391c2, 45.0 m east (11.5x17.0 m, 175 m2), REJECTED as misplaced name on a neighbour; dimensions + point-in converge on 11a32be8.

## Stages

1 massing: footprint block, cross-gabled roof, east bay, three porches, two chimneys. 2 openings: 9/1 windows both floors, attic gable windows, doors/transom, porch rail/steps. 3 materials: clapboard/shingle coursing, floor/eave bands, half-timber gables, porch frieze cutouts, foundation, brackets. Candidate = stage 5 (see below), PENDING RE-JUDGE.

## Stage 5

5 judge fixes (HELD 3.30): boxed regular 9/1 sash frames with 3x3 upper-sash muntins and solid glass panels (no triangular shards), explicit full-width front porch (square columns, beam, decorative-cutout frieze, return rails, deck skirt), carved door panels + framed operating transom, denser clapboard-below vs decorative-shingle-above coursing with deep belt/corner boards, half-timber studs/rails/diagonal braces. Candidate = stage 5, PENDING RE-JUDGE. Front elevation in `render-front.png`.

## Palette / heights

Cream clapboard/shingle, dark shingle roof, dark-green accent (B&W photos; colour inferred). Eave 6.3 m, ridge 9.7 m, chimneys 10.35 m; Overture height 4.9 m rejected.

## Gaps

Exact paint colours, side-porch side (west assumed from Photo 1), rear window rhythm inferred.

## Judge reviews

# Judge review — 80004299 John D. Conley House

Independent judge: did not sculpt this model; touched only this `JUDGE.md`.
Evidence re-read: nomination Section 7 (NPS text PDF) and building README
evidence/match notes; stage-3 `render.png` viewed. No Overpass used.
Candidate verified byte-identical to stage 3:
`candidate.gltf` == `rounds/stage-3.gltf`
(sha256 a82984f9ffcd3a8bdff6e2c44b646446b32a7ac2c5f9dba90496730f288f35ab).

## Identity

Accepted. Nomination: 718 Ivinson, Laramie; two-storey Victorian wood-frame
dwelling, 31x45 ft, clapboard first storey, decorative shingle second,
half-timbered attic gables with windows, three porches (full-width front,
side, back), carved front door with operating transom, 9/1 double-hung
windows 26x76 in repeated smaller above, two chimneys, master bedroom over
bay. README match: point-in-footprint GERS
11a32be8-5002-4b59-b436-3b47dc3121fa, 9.7x13.0 m / 127 m2, consistent with
31x45 ft (9.4x13.7 m); the named footprint 45 m east was rejected as a
misplaced name on a neighbour. That reasoning is sound on the evidence given.

Single allowed footprintProblem: none — footprint dimensions and point-in match converge.

## Scores (stage 3)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features / identity details | 3.0 |
| Materials / colour | 3.0 |
| Footprint fit | 4.0 |

Mean: 3.30

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint >= 3;
ship-everything — shipped with quality noted, iterate while improving).

Render shows the cross-gabled two-storey mass, east bay, two chimneys,
half-timbered gable suggestion, porches and coursing bands. It does not yet
read clearly as the documented house from the principal elevation: the
full-width front porch and carved door/transom are not legible in the render,
several window openings read as irregular triangular shards rather than
regular 9/1 sash, and the clapboard-vs-decorative-shingle contrast between
storeys is weak.

## Largest remaining discrepancy

Principal-elevation identity: full-width front porch, carved front door with
transom, and regular 9/1 windows are documented defining features but are not
convincingly readable in the stage-3 render; window regularity in particular
regresses visually against the nomination description.

Fixes for next round (not applied by judge): render/check the front elevation
against the nomination photos; make the full-width porch structure, columns
and decorative cutout frieze explicit; regularise every 9/1 sash (smaller
repeat above) so no opening reads as a triangle; strengthen first-storey
clapboard vs second-storey shingle differentiation and half-timber gable
pattern; re-judge.

## Independent stage-5 re-judge

Independent re-judge: did not sculpt or fix this model; appended only this
section to `JUDGE.md`. Evidence: repo `SKILL.md`/`README.md` judge rules,
this file's stage-3 verdict/fix list, building README stage-5 notes,
`render.png` + `render-front.png`, and nomination Section 7/photos from the
shared NPS cache (no fetch needed, no Overpass). Candidate verified
byte-identical to stage 5: `candidate.gltf` == `rounds/stage-5.gltf`
(sha256 f5348c1de0f681ab479448e61b83afc2cbf3651f9652b10a798bc1e45c210f54).

### Identity / footprintProblem

Identity accepted, unchanged: 718 Ivinson St., Laramie; two-storey Victorian
wood-frame house, 31x45 ft, clapboard first storey, decorative shingle second,
half-timbered attic gables, full-width front porch plus side/back porches,
carved front door with operating transom, 9/1 windows repeated smaller above,
two chimneys, master over bay. Point-in-footprint GERS
11a32be8-5002-4b59-b436-3b47dc3121fa at 9.7x13.0 m remains consistent with
the documented plan; the named neighbour footprint stays rejected.

footprintProblem: `none` (single allowed value).

### Scores (stage 5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features / identity details | 3.5 |
| Materials / colour | 3.0 |
| Footprint fit | 4.0 |

Mean: 3.40

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint >= 3).
Ship-everything: shipped with quality noted; iterate up to 10 rounds while
improving, do not withhold for scoring below the bar.

Stage-5 fixes partly land: the front/west render now reads with an explicit
full-width porch (columns, beam, cutout frieze, rails, steps), a legible
front door/transom zone, half-timbered front gable, two chimneys and the
cross-gabled mass. Regression/detail check: front sash are more regular than
stage 3, but the east/bay elevation in `render.png` still shows several
openings as irregular triangular/diagonal shards, and both storeys still read
as similar horizontal coursing — the clapboard-below vs decorative-shingle-
above contrast is not yet convincing. Colour remains inferred from B&W
photos, as documented.

### Largest remaining discrepancy

Window regularity and storey-material contrast on the non-front elevations:
documented regular 9/1 sash (smaller repeat above) and the clapboard/shingle
split still do not read cleanly outside the front elevation, with triangular
shard artifacts persisting around bay/side windows.
