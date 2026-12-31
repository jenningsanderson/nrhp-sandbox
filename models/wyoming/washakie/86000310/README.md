---
nrhp_ref: '86000310'
name: Worland House
state: wyoming
county: Washakie
city: Worland
address: 520 Culbertson Ave.
gers_id: 4ea03f9c-8ad9-402b-bbbd-40fd2ccc98d4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; provisional/assumptive reassignment; anchor unverified
lon: -107.96203987777778
lat: 44.01448832222222
eave_height_m: 3.7
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000310
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; provisional/assumptive reassignment; anchor unverified
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.96203987777778
  lat: 44.01448832222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000090000000940924891fd5ac00bdb0539de014640329f628b93fd5ac017e5e324de014640a9e9697693fd5ac06dc7d45dd9014640e54c6e6f92fd5ac0d2020f67d9014640322fd16a92fd5ac091ff136dd80146400f8a9c7491fd5ac0f63a4e76d80146402de8627891fd5ac0d2d4fc42d9014640b62a2e3391fd5ac091138145d90146400940924891fd5ac00bdb0539de014640
  bbox:
  - -107.9621304
  - 44.0144173
  - -107.9619873
  - 44.0145942
publishable: false
---

# 86000310 - Worland House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** after stage-5 fix round (see below).

## Evidence (Section 7 + addendum read; Photos 1/3/5 viewed)

- One-storey 1917/18 Craftsman bungalow, rectangular plan, low-pitched front
  gable facing north, full-width front porch enclosed with sliding glass on
  a raised concrete-block basement, four stick-ornament column bases with
  paired square Tuscan columns, clapboard siding, wide unenclosed eaves with
  exposed rafters/beams and decoratively sawn face rafters, gable extensions
  east (larger, large east window) and west, prominent exterior brick
  chimney on east, full-width enclosed rear porch south, shed-roof basement
  addition west. Ceilings over 9 ft; living room over 300 sq ft.

## Match decision

Nearest candidates `c883cc12` (60.7 m2, 3.3 m), `d31f6561` (102.9 m2, 6.4 m)
and `98deaf9d` (120.5 m2, 9.5 m) **rejected** as too small/fragmented for this
house (1,846 sq ft above grade in property records) and read as neighbouring
houses. Reassigned to `4ea03f9c` (195.8 m2, 11.5 x 19.6 m, 13.5 m east of the
NRHP point): its long NS mass matches the long side elevation and rear-porch
leg in Photo 5, and it is the easternmost candidate toward published
coordinates 44.01451,-107.961525. Identity confidence **moderate**; footprint
fit concern: NRHP point sits west of the footprint and published coordinates
east of it, cross-gable bays protrude slightly beyond the outline, anchor
unverified. Coordinator: footprintProblem/reassignment evidence for index.

## Stages

1. Massing: main 10.9 x 16.3 m block, low front gable north with wide eaves,
   rear porch leg, E/W cross-gable bays, east chimney.
2. Openings/features: enclosed porch glass + offset door, paired porch
   columns/bases, bay/side/rear windows.
3. Materials/refinement: raised basement band, exposed-beam brackets,
   entrance steps. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Pale clapboard, dark shingle roof, dark glazing, dark basement band.
Basement 0.9 m, eave 3.7 m, ridge 5.35 m, chimney 6.1 m.

## Gaps

- Identity rests on size/elevation convergence among fragmented neighbours;
  Mapillary (rking panoramas) was tree-obscured and did not confirm.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Judge stage 4: mean 2.40 HELD (2.5/2.5/2.5/2.5, footprint fit 2.0);
largest discrepancy porches/bays not legible. Changes, largest first:
(1) massing rebuilt as house body between distinct full-width front porch
(v 8.6..11.6, solid skirt + sliding glass + lintel) and full-width rear
porch (v -4.7..-1.6, lower shed roof, casement band, back door) inside
the footprint rectangle, footprint rear leg kept as rear projection, main
eave overhang trimmed 0.75 -> 0.55 m; (2) east bay deepened 0.8 -> 1.5 m
with large east + north/south windows, west bay 0.6 -> 1.2 m, west
shed-roof basement addition with window + secondary basement door added;
(3) porch entrance offset west of centre with sidelights, 5-light sliding
glass east / 2-light west, four stick-ornament bases with paired square
columns; (4) brick-red chimney with cap flanked by 4-over-1 windows,
light concrete-block basement (was near-black), regular rectangular
openings throughout. Render: z-buffer render from NE (front porch + east
bay/chimney, Photos 1/3 viewpoint); earlier black bowtie windows were
painter-sort artefacts, not geometry. Skipped: identity/address
re-verification against 520 Culbertson Ave. (coordinator/index task;
identity remains provisional/moderate, anchor unverified). Candidate =
stage 5 (`rounds/stage-5.gltf`), status **pending-rejudge**.

## Judge reviews

# JUDGE — 86000310 Worland House

Independent judge (not the sculptor), 2026-12-30. Very critical pass per repo
SKILL.md judge loop. Evidence: nomination Section 7 (cache Text PDF/txt) and
Photos viewed; render.png and sculpt.py inspected. No sculpt.py/README edits.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule applies: HELD means below bar / iterate, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 2.5 | 2.5 | 2.5 | 2.5 | 2.0 | 2.40 | **HELD** |

## Identity check (separate from geometry)

PROVISIONAL / assumptive reassignment — flagged separately from geometry. Nearest fragmented candidates were rejected and 4ea03f9c chosen by size/long-elevation convergence; NRHP point west and published coordinates east of footprint, anchor unverified, Mapillary tree-obscured. Identity is not confirmed by name/address convergence.

## Evidence summary

Section 7 + addendum: one-storey rectangular Craftsman bungalow, low front gable north, full-width glass-enclosed front porch on raised concrete-block basement, four stick-ornament bases with paired square Tuscan columns, offset porch door (5-light sliding glass east, 2-light west), clapboard, wide unenclosed eaves/exposed rafters and sawn face rafters, E bay larger in detailed addendum (summary text contradicts, saying west larger) with large east window, smaller west bay, prominent exterior brick chimney east flanked by 4-over-1 windows, full-width enclosed rear porch, west shed-roof basement addition. Photos 1/3/5 viewed.

## Largest discrepancy

The full-width porches and cross-gable bays that define the bungalow are not legible: front porch is absorbed into the 10.9x16.3 m main block, rear porch is only ~4.7 m wide (not full-width), and E/W bays project only 0.8/0.6 m under an oversized main roof.

## Regression / detail check

Regression/detail: stage-3=candidate size verified; added brackets/steps do not cure stage-1 massing. Windows render as irregular black bowties, not regular sliding/sash openings; chimney is a roof-material box, not brick; basement band near-black vs light concrete block in photos; no west basement shed addition; porch door centred/symmetric glass vs documented offset/asymmetry; side fenestration sparse and counts do not match addendum (east chimney flankers, bay N/S windows, west sequence).

## Specific fixes (next round, in order)

1. Rebuild massing as house + distinct full-width front porch volume + full-width rear porch; shrink main roof/eaves to photo proportion.
2. Deepen E (larger) and W cross-gable bays with their documented windows; add west shed-roof basement addition and secondary door.
3. Make porch door offset with 5-light east / 2-light west sliding glass, sidelights, stick-ornament bases and paired square columns readable.
4. Brick-red chimney with cap, light concrete-block basement, regular rectangular sash/sliding openings (fix bowtie triangulation).
5. Re-verify identity/address against 520 Culbertson Ave. before treating footprint as confirmed; record reassignment evidence in index.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop. Section 7 + addendum read; Photos 1/3/5 and render.png viewed;
sculpt.py inspected for hidden elevations. Render artefacts discounted —
only geometry scored. Candidate = rounds/stage-5.gltf (hash-verified).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| Mean | 3.00 |

Verdict: HELD

Identity flag: PROVISIONAL / assumptive reassignment (flagged separately
from geometry) — nearest fragmented candidates rejected, 4ea03f9c chosen by
size/long-elevation convergence, NRHP point west and published coordinates
east of the footprint, anchor unverified. Identity not confirmed by
name/address convergence.

Improved/regressed: IMPROVED vs stage 4 (2.40 -> 3.00), with one detail
regression. Front and rear porches are now distinct full-width volumes,
offset door with 5-light east / 2-light west sliding glass, four bases with
paired columns, deepened E/W bays, west shed basement addition, brick-red
chimney flanked by windows, light concrete-block basement, regular
rectangular openings. But the single main gable still swallows the house:
it is oversize and dark with pointed eave tips (geometry, not render
artefact), the west bay roof pokes through it as a detached triangle, the
front gable triangle is blank with no stick ornament or exposed/sawn
rafters legible, porch glass is overscale black panels, columns merge into
the skirt, the door renders red-brown, and rear casements (4 in code) do
not match the addendum (back door with sidelights, five casements one side,
one the other).

## Largest remaining discrepancy

The roof/massing still defeats the bungalow read: one giant dark gable
spanning porch-to-porch makes a low, wide-eaved Craftsman house look like a
barn with a glass front, and the cross-gable bays protrude beyond the
footprint outline while the rear leg is an invented projection — so
footprint fit (2.5) and provisional identity together keep it below the
bar. Next round: shrink/lower the main roof to photo pitch with distinct
porch roof planes and no pointed tips, integrate bay roofs so none pierce
the main slope, add legible stick ornament/exposed beams/sawn face rafters,
correct rear-porch fenestration to the addendum, de-redden the door, and
re-verify identity/address at 520 Culbertson Ave. before treating the
footprint as confirmed.
