---
nrhp_ref: '76001960'
name: Stock Center
state: wyoming
county: Park
city: Cody
address: 836 Sheridan Ave.
gers_id: a2a54d5f-62e5-4211-a3c7-f473a4192977
status: held
footprint_problem: too-big
lon: -109.0705432
lat: 44.5254806
eave_height_m: 3.4
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001960.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001960.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001960
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; historic block inset inside oversize outline; demoted south
    additions render as detached slab (re-judge regression noted)
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.0705432
  lat: 44.5254806
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  footprint_version: 3
  footprint_wkb_hex: 010300000001000000080000003a234a7b83445bc0db47139447434640c13f000487445bc0230e7e8747434640c744eff986445bc07980dd9f4143464075c8cd7083445bc032ba72ac414346403a0c416983445bc05ea7ec4f3d434640caa1eafc80445bc0281e61623d434640536eec2381445bc04d8d2b89474346403a234a7b83445bc0db47139447434640
  bbox:
  - -109.0707407
  - 44.5253086
  - -109.0703728
  - 44.5256219
publishable: false
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; historic block inset inside oversize outline; demoted south
  additions render as detached slab (re-judge regression noted)
---

# 76001960 - Stock Center

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3,
sha256 fb960857c3e016f0b1c5e6e93484de9c1658c86686e2648b4e917b48906a4a9d). Rendered with `pipeline/manual/render_fit.py`
(`render.png`, NE view) and visually compared with the nomination
photos; texture carries the wall colour (no near-white texture wash).
No generic generator, no photo textures, no Mapillary. Index/county
README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**,
publishable false. Nomination Text+Photos fetched cache-first sequentially
from NPS pdfhost (200s, no 429) to the shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

Built 1927 as the original Buffalo Bill Museum, patterned on the TE Ranch house: one-story rambling lodgepole-pine log ranch house, overall about 50 x 70 ft leaving out irregular angles, entrance/lobby plus six exhibit rooms; later rear log barn, wagon shed, bunkhouse and board-fence courtyard are non-historic additions. Single nomination photo (view looking SW): gabled log east end with small windows, lower log/porch wing west, stone porch piers, lawn with totem and flagpole. Now Cody Visitor Center / Chamber / Cody Country Art League.

## Match decision / footprintProblem evidence

Top candidate a2a54d5f-62e5-4211-a3c7-f473a4192977 v3 'Visitor Center Cody' (score 51.0, 5.2 m, 744.9 m2, height 4.42 m) at 836 Sheridan; its north rectangle is duplicated as bd4bb5e8 'Cody Arts' (344.1 m2, ~17 x 20 m, close to documented 50 x 70 ft), and the L-outline adds the south rear wing/additions. Identity firm by occupant names and address; outline merged, footprintProblem: `too-big` (single value). Model subdivides into main north log block (Sheridan front) plus lower south rear wing. Anchor is the footprint ring vertex-mean, unverified; never
the NRHP point.

## Stages

1 Massing: main one-story log block with E-W gable, lower south rear wing, chimneys. 2 Openings/features: north entry and regular log windows, gable-end windows, rear-wing windows/door, north porch on log posts with stone piers, steps. 3 Materials: horizontal log-course bands, stone foundation, eave shadow band, corner log ends; clapboard texture carries the brown log colour.

## Palette / heights

Brown lodgepole logs, dark shingle roof, stone foundation/piers, dark sash. Eave 3.6 m, ridge 5.6 m photo-estimated (Overture height 4.42 m between).

## Gaps

Only one distant nomination photo; window rhythm and porch placement are generic-regular, rear additions (barn/wagon shed/bunkhouse/fence) represented only as the lower south wing, totem/flagpole not modelled. No Mapillary needed.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Judge stage 3: mean 2.80 HELD (massing 2.5, openings 3.0, features
2.5, materials 3.5, footprint fit 2.5), footprintProblem `too-big`
(single value, unchanged). Stage 5 (`rounds/stage-5.gltf` ==
`candidate.gltf`, sha256
e55716bd2aca80250518e49d34606c8ab17ed6a105530017495f29f65e8300e7;
stages 1-3 unchanged, hash-verified; `render.png` NE re-rendered,
east also viewed): historic block rebuilt at documented 70x50 ft
(21.3x15.2 m) as offset narrow gabled log wings — gabled east end
(E-W ridge), lower west wing, south central wing — irregular inset
inside the merged L outline (envelope u -12.1..9.2, v 0.3..15.5,
north front aligned, E/W/S inset); roofs steepened (7.2-8 m spans,
ridges 4.9-6.0 m, eaves 2.9-3.4 m, chimney 6.5 m); recessed north
entrance notch with legible stone-pier porch; window rhythm varied
by wing. South rear additions demoted: low (2.0 m), flat-capped,
plain, inset, no log courses — explicitly non-historic and visually
subordinate. Still HELD/pending-rejudge (merged outline). Anchor
unchanged (merged footprint ring vertex-mean, unverified).

## Judge reviews

# JUDGE — 76001960 Stock Center

Independent judge (did not sculpt this model), stage 3, very critical pass.
Evidence checked: README nomination Section 7 summary + single nomination
photo description, `sculpt.py`, `render.png` (NE view). No Overpass used.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule: HELD means below the bar / iterate and ship honestly labelled, not
withheld. A provisional/merged footprint is not passed.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`, sha256
`fb960857c3e016f0b1c5e6e93484de9c1658c86686e2648b4e917b48906a4a9d`,
matching README.

## Evidence

Built 1927 as the original Buffalo Bill Museum, patterned on the TE Ranch
house: one-story rambling lodgepole-pine log ranch house, overall about
50 x 70 ft leaving out irregular angles, entrance/lobby plus six exhibit
rooms; rear log barn, wagon shed, bunkhouse and board-fence courtyard are
later non-historic additions. Single photo (view SW): gabled log east end
with small windows, lower log/porch wing west, stone porch piers, lawn
with totem and flagpole. Now Cody Visitor Center / Chamber / art league
at 836 Sheridan Ave.

## Identity / footprintProblem

Identity is STRONG (GERS `a2a54d5f-62e5-4211-a3c7-f473a4192977` v3 named
'Visitor Center Cody' at the listed address, north rectangle duplicated
as 'Cody Arts'), but `footprintProblem: too-big` is correct: the 744.9 m2
L-outline merges the historic block with the south rear wing/additions.
The model then fills that merged outline — main block modelled
28.5 x 19.9 m against the documented ~21.3 x 15.2 m (70 x 50 ft), i.e.
roughly a third too long and too deep, plus a full lower south rear wing
representing the non-historic additions as if part of the resource.
Anchor is the merged ring vertex-mean, unverified. Filling a too-big
outline is not a footprint fit.

## Scores (0-5)

| Category | Score |
|---|---:|
| Massing / roof | 2.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **2.80** |

**Verdict: HELD** (mean < 3.5, categories < 3, footprint fit < 3).

The render reads as one giant shallow-gabled log warehouse (19.9 m deep,
only 2.0 m rise) with a rear wing, not a rambling irregular-angle ranch
house: the irregular plan, gabled east end and lower west porch wing of
the photo are regularised away, window rhythm is generic-regular on every
elevation from one distant photo, and the north porch on stone piers is
present but small/offset and barely legible. Log-course bands, stone
foundation and brown palette are the best part.

## Largest remaining discrepancy

Scale and plan: the historic 50 x 70 ft rambling log house has been
inflated to fill the merged Visitor Center outline (main block
~28.5 x 19.9 m plus rear-addition wing), so both its size and its
single-block silhouette contradict the nomination, even though the
outline it fills is the matched footprint.

## Specific fixes for next round

1. Rebuild the historic block at documented ~50 x 70 ft with its
   irregular angles / gabled east end / lower west wing from the photo,
   inset within the too-big outline; demote or drop the south rear
   additions wing, or model it explicitly as non-historic and visually
   subordinate.
2. Steepen/narrow the main roof so it reads as a log ranch house, not a
   warehouse slab; make the porch with stone piers legible at map scale.
3. Evidence window rhythm from current imagery (with attribution) rather
   than a generic regular grid on all elevations.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix), 2026-12-30. Evidence: stage-3
judge above (2.80 HELD), README nomination Section 7 summary/single-photo
description and stage-5 fix note, `sculpt.py`, NE `render.png` viewed.
No Overpass used. Candidate == `rounds/stage-5.gltf` verified by sha256
`e55716bd2aca80250518e49d34606c8ab17ed6a105530017495f29f65e8300e7`
(both files); glTF extras: `held: true, stage: 5,
footprintProblem: too-big, status: pending-rejudge`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD = below bar / iterate, shipped honestly labelled,
not withheld; a merged/provisional footprint is not passed.

Identity: STRONG — GERS `a2a54d5f-62e5-4211-a3c7-f473a4192977` v3 named
'Visitor Center Cody' at 836 Sheridan Ave., north rectangle duplicated as
'Cody Arts'. footprintProblem: `too-big` (single value, unchanged,
correct) — the 744.9 m2 L-outline merges the historic ~50 x 70 ft log
block with south rear additions (later barn/wagon shed/bunkhouse/fence).
Stage 5 correctly rebuilds the historic block at documented 70 x 50 ft
inset inside the outline and demotes the additions; anchor remains the
merged ring vertex-mean, unverified, never the NRHP point.

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.0 | 2.5 | 3.0 | 2.5 | 2.80 | **HELD** |

Real gains: no longer a 28.5 x 19.9 m shallow warehouse — offset narrow
gabled log wings, steepened roofs, gabled east end, log courses and
stone foundation read as a rambling log ranch house; window rhythm varied
by wing. Massing +0.5 over stage 3.

## Largest remaining discrepancy

The demoted south additions render as a detached, near-black flat-roofed
slab floating far from the historic block (model bbox ~24 x 33 m), which
reads as a second, wrong building rather than subordinate non-historic
rear additions — it re-inflates the silhouette the inset just fixed and
keeps footprint fit at 2.5. The recessed north entrance/stone-pier porch
is not legible in the NE render, and with one distant nomination photo
the fenestration remains generic-regular, hence features 2.5.

## Regression check

Historic-block scale/plan/roof steepness genuinely cured vs stage 3; log
material retained but roofs/addition render near-black, hence materials
3.0 (was 3.5). No stage-3 strength otherwise lost. Next: attach/shrink/
lighten or drop the demoted addition so it cannot read as a separate
building; make stone-pier porch legible; evidence window rhythm from
current imagery with attribution. Until then HELD on the merged outline.
