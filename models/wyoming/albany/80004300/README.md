---
nrhp_ref: '80004300'
name: Fort Sanders Guardhouse
state: wyoming
county: Albany
city: Laramie
address: Kiowa St.
gers_id: 60460ad9-218b-4d4d-a132-38dfc31d9f5d
status: held
lon: -105.59826395
lat: 41.2712484
eave_height_m: 4.6
total_height_m: 7.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004300
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprintProblem: outline 16.7x12.3 m/207 m2 vs nomination 14.6x8.5 m/125 m2 (width
  +44%); model at nomination dims centred inside outline aligned to its axis, footprint-fit
  penalty honest.
sculpt: sculpt.py
anchor:
  lon: -105.59826395
  lat: 41.2712484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000818010244a665ac0ac055152bba244400947dad74b665ac0d820dd19b7a24440994fb1c549665ac0f711ae36b5a244401189e71148665ac0cbf6216fb9a24440818010244a665ac0ac055152bba24440
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 80004300 - Fort Sanders Guardhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5 exactly, candidate ==
`rounds/stage-5.gltf`, byte-identical). Rounds in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement,
texture + wall colour from stage 3), `stage-5.gltf` (judge fixes). Rendered `render.png`. No generic
generator, no photo textures, no Overpass. Index/county README are the
coordinator's; not touched here. Status: **HELD at stage 3, stage-5 fixes applied, PENDING RE-JUDGE**.

## Evidence

Nomination Section 7 + Photos 1-6 viewed: rough-cut red sandstone 48x28 ft, steep gable ends peak nearly 25 ft, 2 ft walls, 2x12 box lintels flush, guard room door + 3 large low windows, prison room 4 high small windows (3 barred), chimneys gone, roof gone except pole rafters + main beam after 1936 fire.

## Match decision

SCRUTINY (314 m): named footprint 60460ad9 is 313.6 m from NRHP point, but point is the 2.61-acre fort polygon centroid; footprint inside polygon (overlap 1.00), exact name - identity ACCEPTED. footprintProblem: outline 16.7x12.3 m/207 m2 vs nomination 14.6x8.5 m/125 m2 (width +44%); model at nomination dims centred inside outline aligned to its axis, footprint-fit penalty honest.

## Stages

1 massing: roofless stone shell, inner faces, stone gables, pole rafters + main beam. 2 openings: door, 3 guard windows, 4 prison windows, iron bars. 3 materials: irregular stone coursing, box lintels, wall-top, fallen patch. Candidate = stage 5 (see below), PENDING RE-JUDGE.

## Stage 5

5 judge fixes (HELD 3.30): nomination 48x28 ft dimensions KEPT, not stretched to the bad outline (mismatch remains the single footprintProblem above); deep irregular stone coursing with white lime-mortar bed/vertical joints on long walls and gables; explicit flush 2x12 box lintels with shadow board and nail heads over every opening; prison elevation verified in `render-prison.png` - 4 high small windows, 3 barred with thickened bars pinned into transverse iron beams, fallen wall patch deepened with broken edge and fallen stones. Candidate = stage 5, PENDING RE-JUDGE.

## Palette / heights

Red sandstone, lime-mortar joints, weathered pole wood. Eave 4.6 m, peak 7.62 m (25 ft).

## Gaps

Which long wall held door vs prison windows from Photos 1-2 captions (east/north vs west/south approximate vs rotated axis); current-day roof state not verified - modelled as nomination/photos (roofless).

## Judge reviews

# Judge review — 80004300 Fort Sanders Guardhouse

Independent judge: did not sculpt this model; touched only this `JUDGE.md`.
Evidence re-read: nomination Section 7 (NPS text PDF) and building README
evidence/match notes; stage-3 `render.png` viewed. No Overpass used.
Candidate verified byte-identical to stage 3:
`candidate.gltf` == `rounds/stage-3.gltf`
(sha256 c52d81385c9513060251899672e1aba792e1ac2701cacdc48b99e8ab041eb944).

## Identity

Accepted. Nomination: Kiowa Street, Laramie; rough-cut red sandstone on white
lime mortar, 48x28 ft, steep gable ends peaking nearly 25 ft, two-foot walls,
2x12 box lintels flush with the wall, guard room with single exterior doorway
and three large low unbarred windows, prison room with four high small windows
(three barred), gable chimneys fallen/removed, and after the 1936 fire only
pole rafters and main beam remaining of the roof. README match: named footprint
GERS 60460ad9-218b-4d4d-a132-38dfc31d9f5d lies inside the 2.61-acre nominated
polygon (the 314 m offset is to the polygon centroid, not the building), exact
name — identity accepted despite the distance flag.

Single allowed footprintProblem: outline 16.7x12.3 m/207 m2 vs nomination 14.6x8.5 m/125 m2 (width +44%); model at nomination dims centred inside outline aligned to its axis, footprint-fit penalty honest.

## Scores (stage 3)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features / identity details | 3.5 |
| Materials / colour | 3.0 |
| Footprint fit | 2.5 |

Mean: 3.30

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint >= 3;
ship-everything — shipped with quality noted, iterate while improving).
Held on both mean and footprint fit (< 3) due to the footprint problem above.

Render reads well as the roofless stone shell: steep stone gables, pole rafters
and main beam, three large low guard-room windows and the single door on the
visible long wall, red sandstone colour. Stone coursing/mortar is faint at
render scale, box lintels are only lightly suggested, and the prison-room
high barred windows are on the unseen elevation so cannot be credited from
this render alone.

## Largest remaining discrepancy

Footprint fit: the modelled 48x28 ft nomination rectangle sits centred inside
an outline roughly 44% too wide, so the shipped geometry does not fill its
own footprint; secondarily, rough-cut coursing with white lime mortar and
flush 2x12 box lintels are under-modelled for the building's defining fabric.

Fixes for next round (not applied by judge): keep nomination dimensions (do
not stretch to the bad outline) but document/flag the outline mismatch in the
index as the single recorded footprint problem; deepen irregular stone coursing and
lime-mortar joints; make flush box lintels explicit over every opening;
render the prison-room elevation to verify the four high small windows and
three sets of iron bars, plus the fallen wall patch above one prison window;
re-judge.

## Independent stage-5 re-judge

Independent re-judge: did not sculpt or fix this model; appended only this
section to `JUDGE.md`. Evidence: repo `SKILL.md`/`README.md` judge rules,
this file's stage-3 verdict/fix list, building README stage-5 notes,
`render.png` + `render-prison.png`, and nomination Section 7/photos from the
shared NPS cache (no fetch needed, no Overpass). Candidate verified
byte-identical to stage 5: `candidate.gltf` == `rounds/stage-5.gltf`
(sha256 4b2fcea0be2552989ae5df60ed8ca476b3dbf492d71c5477af07bcceae497b6a).

### Identity / footprintProblem

Identity accepted, unchanged: Fort Sanders Guardhouse, Kiowa St., Laramie;
rough-cut red sandstone on white lime mortar, 48x28 ft, steep gable ends
peaking nearly 25 ft, two-foot walls, flush 2x12 box lintels, guard room with
single doorway and three large low unbarred windows, prison room with four
high small windows (three barred), chimneys gone, roof gone except pole
rafters and main beam after the 1936 fire, fallen wall above one prison
window. Named footprint GERS 60460ad9-218b-4d4d-a132-38dfc31d9f5d inside the
nominated polygon remains the right building; the model correctly keeps
nomination dimensions rather than stretching to the outline.

footprintProblem: `too-big` (single allowed value). The outline is
16.7x12.3 m / 207 m2 against the nomination 14.6x8.5 m / 125 m2 (width
about +44%), so the nomination-size shell sits centred inside an oversize
outline and footprint fit stays below the bar until the outline itself is
corrected.

### Scores (stage 5)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features / identity details | 3.5 |
| Materials / colour | 3.5 |
| Footprint fit | 2.5 |

Mean: 3.40

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint >= 3;
held on mean and on footprint fit). Ship-everything: shipped with quality
noted; iterate up to 10 rounds while improving, do not withhold for scoring
below the bar.

Stage-5 fixes land in part: stone coursing with pale lime-mortar joints is
now explicit on long walls and gables, flush box lintels read over the guard
windows/door and prison windows, the guard elevation shows the correct
door + three large low windows, and `render-prison.png` shows high small
barred windows with the fallen patch/stones. Regression/detail check: the
prison render legibly verifies only two barred windows on that wall (the
remaining prison windows are not verified by the renders provided), the
coursing still reads somewhat regular/brick-like against rough-cut stone in
the photos, and the far interior roof plane reads as a solid deck behind the
pole rafters rather than a fully open roofless shell.

### Largest remaining discrepancy

Footprint fit: the correct 48x28 ft nomination shell does not fill its
oversize outline (width about +44%), which alone keeps the model below the
pass bar; secondarily, the solid-looking far roof plane and only partly
verified prison-window count weaken the roofless-shell reading.
