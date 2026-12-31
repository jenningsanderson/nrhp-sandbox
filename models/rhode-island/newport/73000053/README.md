---
nrhp_ref: '73000053'
name: Portsmouth Friends Meetinghouse Parsonage and Cemetery
state: rhode-island
county: Newport
city: Portsmouth
address: 11 Middle Rd. and 2232 E. Main Rd.
gers_id: 96f7f32b-2a54-40f4-8402-2c45e1043371
overture_version: 4
status: held
lon: -71.2542753
lat: 41.5905668
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000053
sculpt: sculpt.py
anchor:
  lon: -71.2542753
  lat: 41.5905668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000001810108244d051c0b884324399cb4440788b76cb44d051c0a675656199cb44406c25749744d051c0fee8407b9acb44400069499146d051c02e814a4b9bcb4440e73ae86d47d051c089963c9e96cb4440521c51eb47d051c095fc3ed296cb44405e82531f48d051c03c8963b895cb4440538149e045d051c0b4bffdca94cb4440cb86359545d051c0adb4d66196cb44404247061445d051c078cf262c96cb44401810108244d051c0b884324399cb4440
  bbox:
  - -71.2544022
  - 41.590477
  - -71.2541809
  - 41.590683
publishable: false
held_reason: provisional pool reassignment at published Portsmouth coords (matches
  point wrong-place Jamestown); meetinghouse main building, parsonage/cemetery unmodelled;
  identity provisional
footprint_problem: one-of-several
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
  held_reason: provisional pool reassignment at published Portsmouth coords (matches
    point wrong-place Jamestown); meetinghouse main building, parsonage/cemetery unmodelled;
    identity provisional
  sculptor_agent: a753997f-7b9e-46a4-9582-151a08daebc6
  judge_agent: 2321ecea-901f-442d-87a0-90d776601296
  fix_agent: 32319435-b1e6-4a1a-9906-a94bac06d8ef
  rejudge_agent: 33e82cf5-4dc1-41ff-80c8-f8f80441e0dd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000053 — Portsmouth Friends Meetinghouse Parsonage and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone (see report). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos.
**Stage-3 fix after independent judge (stage-3 3.5/3.5/3.5/3.5/2 = 3.20 HELD, unsure-match (superseded)); awaiting re-judge, no new score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Meeting house built 1699-1702: large plain two-story shingled frame building, two end interior brick chimneys, moderately tall hipped roof, facing east near Quaker Hill crest; present form two bays deep five slightly irregular bays long, 15/15 sash main level 10/15 gallery (10/10 above front vestibule), enclosed vestibule and small one-story hip-roofed south office ell late-19th-century, small enclosed pedimented north portico. Parsonage 1891 small story-and-a-half cross-gable cottage with open porch north of horse-shed site, cemetery behind: complex, main meetinghouse modelled only. Photo 1: white long facade, hip roof, vestibule with two doors, end chimneys.

## Match decision

NRHP point in matches file (-71.37458,41.51438, Jamestown) is ~10km from Portsmouth address and its 59m2 top candidate is wrong place, rejected. Published coordinates 41.59111,-71.25444 / place 41.590565,-71.254086; previous d8f929fe E-W footprint rejected on rematch; chosen 96f7f32b v4 N-S meetinghouse (see Stage-3 rematch). Provisional, one-of-several (parsonage/cemetery unmodelled, parsonage separate later).
Chosen GERS 96f7f32b-2a54-40f4-8402-2c45e1043371 (Overture version 4) after stage-3 rematch (see below); previous d8f929fe rejected.
Anchor = footprint ring vertex-mean (-71.25427533, 41.59056679), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented palette/texture in `sculpt.py`,
   panelized walls/roofs, openings proud; eave 6.8m / total 9.8m
   from documented storeys/form.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent re-judge after stage-3 fix.

## Stage-3 rematch/resculpt (judge stage-3: 3.5/3.5/3.5/3.5/2 = 3.20 HELD, unsure-match (superseded))

REMATCH + RESCULPT: d8f929fe E-W rectangle rejected. Pool search (overture-ri-candidates.json) around 11 Middle Rd/2232 E Main: no footprint contains either published coord; 96f7f32b v4 (232m2, 20.5x10.5m, N-S long axis 77deg, east vestibule bulge, south-west office-ell bulge, place coord 41.590578,-71.254106 ~6m east of east facade) is defensible meetinghouse. Modelled east-facing: vestibule east with white outlined doors, office ell south, pedimented portico north, men's south/women's north, foreshortened 10/10 gallery window above vestibule, brick end chimneys, white shingled/clapboard texture. d8f929fe = separate E-W building immediately north; 43c877d5 cottage NE = parsonage candidate, scoped separate later; cemetery/walls structures later. One-of-several.
Panelized walls/roofs, openings proud, valid texture in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-3.gltf`, sha256 `dcd34c0299909025575d321ad5dc97ed4cf31ee9276009efc91e51eea5a4e49a` (exact hash verified).
Facade-facing z-buffer renders (cache-newport-6/judge/73000053-stage3-sheet.png)
were rendered from that exact candidate hash and compared with
Section 7/photos. Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 73000053 Portsmouth Friends Meetinghouse Parsonage and Cemetery

Independent critical judge (Newport tranche N6; did not sculpt these).
Scored against nomination Section 7 + Photos in cache-newport-6 and own
facade-facing z-buffer renders (cache-newport-6/judge/73000053-sheet.png (own z-buffer renders: from +z/-z/+x/-x facade-facing, two isometrics, top; +z=south, -z=north, +x=east, -x=west)), not the
sculptor's isometric rear-biased render. Candidate hash verified equal to
rounds/stage-3.gltf (sha256 match) before scoring; geometry unchanged.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: orientation/identity: the modelled long facade with vestibule faces south on an east-west rectangle, but Section 7 says the meetinghouse faces east (Middle Road on the east, men's southern two-thirds / women's northern third, office ell on the south, portico on the north) — a north-south long axis; neither published coordinate falls inside the chosen footprint
footprintProblem: unsure-match

## Identity / match assessment

Provisional pool reassignment NOT accepted as settled. The matches-file
point in Jamestown (~10 km away) was rightly rejected, but I verified
both Portsmouth coordinates cited in the README (41.59111,-71.25444 and
41.590565,-71.254086) fall OUTSIDE chosen d8f929fe (220 m2 rectangle,
22.6x14.9 m bbox, long axis east-west). A five-bay-long/two-deep plan
fits the building type, yet the footprint's east-west long axis
contradicts the documented east-facing, north-south arrangement, so
this may be the wrong building, a rotated/wrong Overture rectangle, or
a misread orientation — it must be resolved against the site before
the model can pass. footprintProblem superseded from one-of-several to
unsure-match for this reason (one-of-several also still applies).

## Per-category justification

- Massing/roof 3.5/5: as a building form, plain two-storey block,
  moderately tall hipped roof, end chimneys, enclosed front vestibule,
  small hip-roofed office ell — all match Section 7/photo 1. Scored as
  form only; orientation is scored under footprint.
- Openings/bays 3.5/5: five bays long, tall main-level sash, shorter
  gallery windows, vestibule with two doors and windows. Upper windows
  above the vestibule should be foreshortened 10/10 (near-square in
  photo); doors render black vs white in photo.
- Features 3.5/5: vestibule and office ell present; the pedimented
  north portico is placed on the rear long facade near one end instead
  of the north end, consistent with the orientation problem.
- Materials/color 3.5/5: pale shingled walls and grey hip roof are the
  right family (photo: white); chimneys black vs brick.
- Footprint fit 2/5: see identity — published points outside, long
  axis contradicts documented orientation, anchor unverified.

## Scope assessment — meetinghouse only vs nomination

Section 7 is explicit: "Walls, cemetery, and parsonage are included
with the meeting house in this nomination", the parsonage (1891,
story-and-a-half cross-gable cottage with open porch, north of the
horse-shed site) "completes the group", and the cemetery (c.1706)
bounds the meetinghouse on south/west/north. Modelling the meetinghouse
as the main building is the correct first unit under the skill
(complexes model the matched building and flag the rest), and
one-of-several is the right flag — but it is not the whole nomination:
the parsonage is a contributing building that needs its own footprint
match and model, and the cemetery/walls are structures for the later
structures pass. Ship the meetinghouse labelled one-of-several; do not
present it as the complete 73000053 resource.

## Fix list (next round, largest first)

1. Resolve identity/orientation first: check the footprint against the
   Middle Road/Hedley Street site and sketch plan; if the meetinghouse
   footprint is the north-south building, re-root and rotate the model
   so the vestibule faces east, office ell south, portico north.
2. White doors, brick chimneys, foreshortened windows above vestibule.
3. Model or separately queue the parsonage (below).

## Independent re-judge — stage-5 (stage-3 rematch Portsmouth)

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-3 verified in README and by hash (sha256 dcd34c029990...).
Re-judge scores: massing 3.5, openings 4.0, features 3.5, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Identity is defensible but not proven: no published coordinate falls inside 96f7f32b (place coordinate ~7 m east of the east facade, published coordinate ~49 m north), the footprint carries no name, and parsonage/cemetery/walls are unmodelled (one-of-several); roof is brown rather than grey shingle.
footprintProblem: one-of-several

- Candidate verified byte-identical to rounds/stage-3.gltf (rematch resculpt), sha256 dcd34c029990... = README hash; bbox 19.9x24.0 m in rotated local frame, height 10.6 m, 0 degenerate tris.
- Own facade-facing z-buffer sheet cache-newport-6/rejudge-renders/73000053-sheet.png vs README Section 7/photo evidence; footprint WKB from README decoded independently by re-judge.
- Rematch verified geometrically: 96f7f32b v4 polygon 230 m2, bbox 18.4 m E-W x 21.9 m N-S, long axis north-south (PCA syy>sxx), rejecting the previous d8f929fe east-west rectangle whose south-facing vestibule contradicted Section 7. East side has the vestibule bulge (east vertices E+7.1/N+4.8, E+6.7/N+8.9) and south-west office-ell bulge (E-11.3/N-7.1); place coordinate 41.590578,-71.254106 is 7.1 m east of the east facade (README ~6 m), published 41.59111,-71.25444 is 49 m north, outside. Anchor inside polygon.
- Model now east-facing as documented: five slightly irregular bays long/two deep, tall main sash with shorter gallery windows and foreshortened near-square window above the enclosed east vestibule with white doors, one-storey hip-roofed office ell south, pedimented portico on north end, two interior brick-brown end chimneys, white shingled walls, moderately tall hipped roof. Identity defensible on orientation+bulges+size+place-coordinate adjacency, not confirmed; one-of-several (parsonage candidate separate, cemetery/walls later), footprint fit capped 3.0.
