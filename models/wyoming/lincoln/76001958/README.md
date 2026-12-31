---
nrhp_ref: '76001958'
name: Penney, J. C., House
state: wyoming
county: Lincoln
city: Kemmerer
address: Railroad Park
gers_id: 1590425e-0770-4789-9ebd-7b9bf330a677
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; orientation provisional (front assumed SW)
lon: -110.536754425
lat: 41.79499175
eave_height_m: 4.3
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001958.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001958.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001958
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; orientation provisional (front assumed SW)
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.536754425
  lat: 41.79499175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000008196dfa58a25bc090018f5ec3e54440b4a1ac295aa25bc060bf7163c4e54440b9443f645ba25bc06ed5bf35c1e54440435c94345aa25bc09e17dd30c0e5444008196dfa58a25bc090018f5ec3e54440
  bbox:
  - -110.5368281
  - 41.7949277
  - -110.5366808
  - 41.7950558
publishable: false
---

# 76001958 - Penney, J. C., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** after stage-5 fix round (see below).

## Evidence (nomination Section 7 read; photos viewed)

Rectangular barely-two-story gable-roof clapboard house, full-length slope-roof shed extension along back; exterior 30 ft along shed x 25 ft wide x 20 ft to peak; full-width front porch, fancy balustrade, 4 columns, hanging fringe duplicating balustrade; moved 1975 to Railroad Park. Photo: white clapboard, front gable end with porch across front, tall narrow windows, shed slope descending to rear, upper front window.

## Match decision

Top candidate accepted: Overture name J.C. Penney House, 39.5 m from NRHP point (park locator offset), 12.4x6.9 m / 86.7 m2 vs documented 9.1x7.6 m / 69 m2 - footprint longer/narrower (footprintProblem: length +36%, likely porch+shed extension in outline, width -9%); name+park location+form converge. Second candidate 665 m2 rejected as neighbouring commercial block. Anchor unverified; front taken as SW gable end.

## Stages

1. Massing: principal volumes/roof forms from Section 7 dimensions and footprint outline.
2. Openings/features: documented doors/windows/bays and identity features.
3. Materials/refinement: bands, foundation/plinth, steps, trim details. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

White clapboard, grey shingle roof, dark openings. Eave 4.4 m, documented peak 20 ft = 6.1 m, porch roof 3.3 m.

## Gaps

- Heights without documented values are photo-proportion estimates, labelled above.
- Anchor unverified; footprint-fit evidence in Match decision for coordinator index/footprintProblem handling.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Judge stage 4: mean 2.80 HELD (massing 2.5, openings 2.5, features 3.0,
materials 3.5, footprint fit 2.5); largest discrepancy giant shed slope
+ 12.4 m modelled length vs documented 9.1 m. Changes, largest first:
(1) rebuilt at documented proportions — 30 ft (9.1 m) along shed incl.
porch x 25 ft (7.6 m) wide x 20 ft (6.1 m) peak, centred in the
12.4x6.9 m footprint (footprintProblem flagged, not stretched); shed
extension slope now springs at 4.0 m with a distinct break below the
main eave to 2.7 m rear, not from near-ridge; (2) orientation corrected
from the photo: porch across the front eave side (not the gable end),
gable ends are the side elevations, main gable regularised (no pointed
overhang), upper side/gable window + tall main/shed side windows added
per photo; (3) porch columns thickened square with capitals, balustrade
and hanging fringe rebuilt as thick trim rails/balusters so the fancy
woodwork reads. Render: z-buffer render from SW (front porch + side
elevation, photo viewpoint). Skipped: verifying front orientation in
Railroad Park on the ground (SW eave-side front assumed from footprint
axis + photo; anchor unverified, coordinator/index to record).
Candidate = stage 5 (`rounds/stage-5.gltf`), status **pending-rejudge**.

## Judge reviews

# JUDGE — 76001958 Penney, J. C., House

Independent judge (not the sculptor), 2026-12-30. Very critical pass per repo
SKILL.md judge loop. Evidence: nomination Section 7 (cache Text PDF/txt) and
Photos viewed; render.png and sculpt.py inspected. No sculpt.py/README edits.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule applies: HELD means below bar / iterate, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 2.5 | 2.5 | 3.0 | 3.5 | 2.5 | 2.80 | **HELD** |

## Identity check (separate from geometry)

STRONG identity (Overture name J.C. Penney House, Railroad Park location) — but ORIENTATION provisional: front taken as SW gable end, anchor unverified, 39.5 m locator offset. Flag orientation separately from identity.

## Evidence summary

Section 7: rectangular barely-two-storey gable-roof clapboard house, full-length slope-roof shed extension along back, 30 ft along shed x 25 ft wide x 20 ft peak, full-width front porch with fancy balustrade, four columns, hanging fringe duplicating balustrade; moved 1975 to Railroad Park. Photo viewed: white clapboard, front gable/porch, tall narrow windows incl. upper side window, shed slope to rear.

## Largest discrepancy

Rear shed extension roof is a single giant slope from near-ridge (5.3 m) to 2.8 m swallowing the back half, and total modelled length 12.4 m vs documented 9.1 m (+36%) makes the barely-two-storey house read long and low with a pointed main-roof overhang.

## Regression / detail check

Regression/detail: stage-3=candidate; porch columns/rails/fringe present but render as thin black sticks, fancy balustrade illegible. Side elevations have only two lower windows each and no upper side window as in photo; front upper window present. Roof triangulation/pointed eave is a detail regression vs simple gable in photo.

## Specific fixes (next round, in order)

1. Rebuild shed extension at documented proportions: lower springing height, distinct break from main gable, total length reconciled to 30 ft incl. porch or footprintProblem flagged.
2. Regularise main gable (no pointed overhang), add upper side window(s) and correct side bay rhythm.
3. Thicken/whiten porch columns, balustrade and hanging fringe so the fancy woodwork reads at map scale.
4. Verify front orientation in Railroad Park (SW assumption) and record evidence.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop. Section 7 read; nomination photo (porch/front north wall, east
side) and render.png viewed; sculpt.py inspected for hidden elevations.
Render artefacts discounted — only geometry scored.
Candidate = rounds/stage-5.gltf (hash-verified).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 4.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| Mean | 3.40 |

Verdict: HELD

Identity flag: STRONG identity (Overture name J.C. Penney House, Railroad
Park location) — ORIENTATION provisional, flagged separately: front taken
as the SW eave side per photo/footprint axis, anchor unverified, 39.5 m
locator offset. Ground verification of front orientation still owed.

Improved/regressed: IMPROVED vs stage 4 (2.80 -> 3.40), no regression.
Rebuilt at documented 30x25 ft / 20 ft peak proportions, porch correctly
across the front eave side with gable ends as side elevations, shed slope
springs at 4.0 m with a distinct break below the main eave instead of
swallowing the back half, four thickened columns with capitals, and the
fancy balustrade + hanging fringe now read clearly at map scale; upper
gable window and tall side windows match the photo. Remaining defects: the
shed roof's far corner sticks out past the side wall as a pointed dark tip
(geometry), the main roof is steep/dark against the white clapboard, the
front door is a black slab partly hidden by fringe, and side fenestration
is asserted symmetric on both gable ends from a one-side photo.

## Largest remaining discrepancy

Footprint fit (2.5) alone holds it below the bar: the documented-size
9.1x7.6 m model centred in the longer/narrower 12.4x6.9 m footprint is
simultaneously ~3.3 m short of the outline's length and ~0.7 m wider than
its width, so it neither fills nor sits inside its matched footprint, with
orientation and anchor unverified. Correctly not stretched to fit — but
until the footprintProblem is formally recorded with a verified anchor and
front orientation in Railroad Park (or a better footprint is found), it
cannot pass. Next fixes after that: trim the shed-roof tip, soften roof
colour/pitch, and evidence the unseen side/rear openings rather than
mirroring the photographed side.
