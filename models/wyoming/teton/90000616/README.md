---
nrhp_ref: '90000616'
name: Murie Residence
state: wyoming
county: Teton
city: Moose
address: Off Moose Wilson Rd.
gers_id: fd32b8c2-b905-4afe-bead-4bf06a4f95a7
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several — main house modelled; studio (2nd contributing,
  16x26 ft immediately north) unmodelled
footprint_evidence: named candidate fd32b8c2 'Murie Residence' (0.4 m from NRHP point,
  253.2 m2, height 4.45 m, OSM+Microsoft ML, name-sim 1.00)
lon: -110.7276504
lat: 43.6498872
eave_height_m: 3.0
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000616.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000616.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000616
sculpt: sculpt.py
anchor:
  lon: -110.7276504
  lat: 43.6498872
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000b000000af50b52792ae5bc089e711482ed34540bca24a8391ae5bc096253acb2cd3454098e60c7b90ae5bc0486e4dba2dd345407a6ea12b91ae5bc0ee64cb4d2fd34540634914b58fae5bc0b779e3a430d345403fc91d3691ae5bc01500e31934d34540a3409fc893ae5bc010edbebe31d34540cd66c4bb92ae5bc065dde45c2fd345405045e0fe92ae5bc035fd231d2fd345405cc5877e92ae5bc08f90dcf52dd34540af50b52792ae5bc089e711482ed34540
  bbox:
  - -110.72777
  - 43.6498045
  - -110.7275212
  - 43.6500275
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000616 - Murie Residence

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256 `f610d85ed5136d72ec04e51df5aa14b63cba9e5227a57ff9e1a9f8ff3a30d36b`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with nomination photos. No generic generator, no photo textures, no Mapillary, never Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first sequentially 2026-12-31 (no 429); MH-1 residence front looking east, MH-2 studio front 3/4 looking northeast viewed. Two contributing log buildings: main house + studio north. House T-shaped 45x65 ft, one story, saddle-notched dressed-log walls natural tan, large inset porch, two intersecting gable roofs, 32 windows (29 1/1 double-hung), four doors, exterior fieldstone + interior brick chimneys, minimal trim.

## Match decision / footprintProblem

Identity firm: exact name at NRHP point, T outline with south wing and west porch strip, extents 16.45x20.14 m in frame vs documented 13.72x19.81 m (eaves/porch). footprintProblem: one-of-several (studio unmodelled). Anchor ring vertex-mean, unverified.

## Stages

1 Main block, south T wing, intersecting gables, inset porch on posts. 2 Window rhythm all elevations, four doors, both chimneys. 3 Log coursing, saddle-notch corners, porch rail, eave trim. Render viewed vs photos (dark low log massing).

## Palette / heights

Natural tan-brown log, dark metal/asphalt roofs. Eave 3.0 m, ridge 4.8 m estimated near footprint height 4.45 m.

## Gaps

Studio and woodshed unmodelled; exact 32-window placement not documented per elevation, rhythm modelled.

## Judge reviews

# JUDGE — 90000616 Murie Residence (stage 3, independent)

Judge did not sculpt this model. Evidence: README/render.png vs cached nomination Text/Photos (Section 7; MH-1 residence, MH-2 studio). No NPS fetch needed (cache complete); never Overpass.
Candidate == stage-3 verified: sha256 `f610d85ed5136d72ec04e51df5aa14b63cba9e5227a57ff9e1a9f8ff3a30d36b` for both files.

## Identity / footprintProblem
Identity firm: exact-named candidate at NRHP point, T outline. footprintProblem **one-of-several**: main house only; studio (2nd contributing, 16x26 ft immediately north) unmodelled. **Partial resource: cannot PASS on the main-house component alone.** Extents oversize vs documented 45x65 ft (eaves/porch).

## Scores (pass: mean >=3.5, no category <3, footprint fit >=3)
| Category | Score | Basis |
|---|---:|---|
| Massing/roof | 3.0 | Low one-story log massing present, but T-plan/intersecting gables read as one large roof slab + wing; large inset porch (distinguishing feature) not legible in render |
| Openings/bays | 2.5 | Far sparser than documented 32 windows; visible windows 4-pane vs 29x 1/1 double-hung; four doors not verifiable from render |
| Features | 2.5 | Both chimneys black slabs vs exterior random fieldstone + interior brick, both flat-capped; porch posts/rail weak; studio missing |
| Materials/color | 2.5 | Dark brown vs documented dressed log, clear varnish, natural tan; roof near-black flat |
| Footprint fit | 3.0 | Exact name/T at point, discounted for oversize extents and missing studio |
| **Mean** | **2.70** | |

## Verdict: HELD (partial one-of-several; well below pass bar)
Largest stage-5 fixes: (1) model the north studio (16x26 ft, gable, 3-bay entry eave, 5 windows, 1 door) or remain held partial; (2) make inset porch + intersecting gables legible and lighten walls to natural tan, roofs to metal/asphalt tones; (3) full 1/1 window rhythm approaching 32 and fieldstone/brick chimneys with flat caps; re-render from MH-1 front-east viewpoint.

## Re-judge — stage 5 (independent critical, 2026-12-31)

Judge did not sculpt. Read SKILL.md, README, prior JUDGE above, cached
nomination Section 7 + MH-1/MH-2 photos, render.png. Candidate ==
rounds/stage-5.gltf verified sha256
`e4dead0df44a34bd3f63cfe685d30482c59dff5d9cb6a75192ad9d19e0f3afad`.
footprintProblem **one-of-several, partial**: main house modelled;
studio (2nd contributing, 16x26 ft immediately north) unmodelled, no
footprint, none invented. Not labelled principal-pass.

| Category | Score | Basis |
|---|---:|---|
| Massing/roof | 3.0 | Low T-plan/intersecting gables improved, but roofs still read as grey slabs and the distinguishing large inset porch is a small applied shed porch projecting from a solid wall, not inset |
| Openings/bays | 3.5 | Documented 32-window count (29 1/1 + 3 casement) and 4 doors modelled; per-elevation placement is invented rhythm, windows read as dark squares, meeting rails faint |
| Features | 3.0 | Porch posts/rail/header present; fieldstone chimney not legible in render, brick chimney small, studio missing |
| Materials/color | 3.5 | Natural-tan dressed log and weathered grey metal/asphalt roofs now correct; gable triangle plain, trim minimal as documented |
| Footprint fit | 3.0 | Exact-named T outline at NRHP point, discounted for oversize extents and missing studio |
| **Mean** | **3.20** | |

**Verdict: HELD** — partial one-of-several and below pass bar.
Regression/detail note: window-count regularity is complexity without
per-elevation evidence (labelled rhythm-only, acceptable if flagged);
porch "inset" claim is not borne out geometrically. Next: model north
studio, make porch truly inset/large. Ship with quality noted.
