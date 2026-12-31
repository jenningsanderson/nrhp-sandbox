---
nrhp_ref: '71000011'
name: Church, Benjamin, House
state: rhode-island
county: Bristol
city: Bristol
address: 1014 Hope St.
gers_id: 0b0b9419-e6d0-4fdf-9cf9-62e09bad408f
overture_version: 2
status: held
lon: -71.27789125
lat: 41.686115
eave_height_m: 6.9
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000011
sculpt: sculpt.py
anchor:
  lon: -71.27789125
  lat: 41.686115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bd8a8c0ec8d151c022e010aad4d74440630b410ecad151c040f9bb77d4d7444051a04fe4c9d151c0666b7d91d0d74440c36169e0c7d151c04852d2c3d0d74440bd8a8c0ec8d151c022e010aad4d74440
  bbox:
  - -71.2779575
  - 41.6860525
  - -71.2778245
  - 41.6861775
publishable: false
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest match score 24.1 dist 15.9m, dimension-convergent;
  rear ell absent from footprint
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest match score 24.1 dist 15.9m, dimension-convergent;
    rear ell absent from footprint
  sculptor_agent: 4a062716-7ab7-4081-aa81-664f57088824
  judge_agent: d784f185-f0d3-4dd3-87b9-d063ee2ef901
  fix_agent: eda886cf-b18e-4a41-bdfb-ddcec18430bc
  rejudge_agent: 26104c0d-719d-450c-9c31-a70bd8a42d4f
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000011 — Church, Benjamin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1908-09 Colonial Revival (Howe and Church), main portion 48x30ft excl. porch facing west set back from Hope St, original rear ell 18x24ft giving T shape; full two stories, hipped roof, four pedimented dormers, three internal brick chimneys, narrow clapboards, wooden quoins, stone foundation full story at rear.
- West elevation symmetrical five bays, center entrance leaded sidelights + semi-elliptical fanlight, six-over-one sash, louvred shutters, splayed lintels with raised keystones, paired side windows.
- One-story porch across entire front, half-hipped roof, six Doric columns framing bays, triglyph frieze, rail, urn-capped newels. Photo p.1 viewed (west front + south side). Rear ell not present in Overture footprint; modelled main block only, flagged.

## Match decision

Chosen 0b0b9419 score 24.1 dist 15.9m area 133.3m2 nearest <=25m on Hope St, flagged assumptive; rectangle 10.3x13.2m converges with documented 48x30ft main block (133.8m2) + porch. Rejected 1b44b69d (1013m2 housing block south), 12578322 (141m2 neighbour north-west), 332cd8e2 (293m2 merged south). Identity: assumptive, dimension-convergent.
Chosen GERS 0b0b9419-e6d0-4fdf-9cf9-62e09bad408f (Overture version 2, score 24.1,
dist 15.9m, area 133.3m2). Anchor = footprint ring vertex-mean
(-71.27789125, 41.686115), never the NRHP point (-71.27803739199999, 41.68592586400007).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.9m/hip top 9.8m from full two stories + dormered hip in photo; Overture height 4.05m rejected as ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-30, per JUDGE.md)

Added the documented original rear ell (18x24 ft = 5.5x7.3 m, two storeys,
hipped roof) east of the main block, giving the T-plan, with the third
chimney through the ell roof; existing rear dormers now flank the ell.
Fenestrated ell east/north/south faces and the main-block east/rear
elevation either side of the ell (was blank); stone foundation plinth at
the rear ell. Added triglyph blocks over porch columns, urn-capped newels,
splayed lintels with keystones on the west elevation, and semi-elliptical
fanlight + leaded sidelights at the centre door; trim whitened
(0.96,0.95,0.92) via post-write material edit. Note: the ell extends
beyond the chosen Overture footprint (which is partial, per JUDGE.md);
no rematch was made in this round. Rendered and compared with ph-1; bay
rhythm unchanged/regular.

## Judge reviews

# Judge — 71000011 Church, Benjamin, House (independent, did not sculpt)

Final scores: 3.5/3.5/3.5/4.0/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Documented rear (east) ell is missing, leaving a blank east wall and only two of three chimneys.
footprintProblem: partial

Pass bar: mean>=3.5, no category<3, footprint fit>=3. Render: render.png (pipeline/render_gltf_png.py on candidate.gltf); wall texture is not shown by that renderer, so materials judged from sculpt.py palette/texture + glTF materials. Evidence: nomination Section 7 + photo ph-1 (west front + south side).

## Per-category justification
- Massing/roof 3.5: Full two-storey hipped-roof main block with full-width one-storey porch, half-hipped porch roof and four pedimented dormers matches ph-1. Missing original rear ell (18x24 ft, T-plan) removes a whole documented mass; main block 13.2 m facade vs documented 48 ft (14.6 m) is short, depth 10.2 m vs 30 ft (9.1 m) is deep.
- Openings/bays 3.5: West elevation symmetrical five bays, centre door, upper shutters, paired rhythm on side elevations (3 bays) — regular, no regression. East/rear elevation is completely blank in the render; splayed lintels/keystones, leaded sidelights/fanlight not differentiated.
- Features 3.5: Six Doric porch columns framing bays, rail, centre steps, corner quoins, dormers present. Only two chimneys (documented three, third through ell roof), triglyph frieze and urn-capped newels missing, stone foundation full storey at rear not modelled.
- Materials/color 4.0: Dark clapboard walls, near-black roof, cream/white trim and quoins match the photograph's dark siding with white trim. Foundation/porch base black band should be stone/brick.
- Footprint fit 2.5: Chosen rectangle 133.3 m2 matches documented main-block area, but the model adds a ~26 m2 porch outside it and omits the ~40 m2 ell, so the shipped plan is partial relative to the documented T-plan building.

## Identity assessment
Assumptive but dimension-convergent: score 24.1, 15.9 m, nearest on Hope St; rectangle area matches 48x30 ft main block and larger neighbours were rejected with reasons. Identity of the main block is plausible; extent is incomplete (ell absent from footprint), so footprintProblem is partial, not wrong.

## Regression/detail check
Bay rhythm regular and symmetrical; dormer count/placement (2 front, 2 rear) correct; chimney count short by one because the ell is missing. No complexity without evidence.

## Fix instructions
1. Add the rear ell (18x24 ft, two storeys, hipped/gabled roof per Section 7) east of the main block, with its chimney (third) and rear dormers either side of the ell roof — or rematch to a footprint that includes it and record the change in index/README.
2. Fenestrate the east/rear elevation and model the full-storey stone foundation at the rear.
3. Add triglyph frieze blocks over porch columns, urn newel caps, splayed lintels with keystones, and fanlight/sidelight door surround.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 4.0/4.0/4.0/3.5/2.5 = 3.6
Verdict: HELD
Largest discrepancy: Completed T-plan ell extends ~40 m2 beyond the chosen Overture footprint, which remains partial (main block only); no rematch recorded, so footprint fit stays below the pass bar despite the building now being complete.
footprintProblem: partial

Justification: Massing 4.0 — two-storey hipped main block, full-width porch, and added two-storey hipped rear ell (7.3x5.5 m) give the documented T-plan (ph-1); ell eave equals main eave and its roof intersection clips a small triangle into the rear wall in the render. Openings 4.0 — symmetrical five-bay west front, paired sides, ell and main rear elevations fenestrated (was blank), fanlight+sidelights added. Features 4.0 — third chimney through ell roof, triglyph blocks, urn-capped newels, splayed lintels/keystones, six Doric columns, four dormers flanking ell. Materials 3.5 — dark clapboard/near-black roof/whitened trim correct, but ell foundation is a 0.7 m white trim plinth, not the documented full-storey stone foundation, and chimneys are near-black accent not brick. Footprint 2.5 — model plan now matches documented building, not the partial footprint (porch also outside it).
Prior largest discrepancy: fixed in geometry — rear ell, third chimney and rear fenestration added; not fixed in footprint terms, as README stage-5 notes no rematch was made.
Regression: minor — white foundation plinth and ell/main roof-intersection triangle are new defects; bay rhythm/dormers regular, no window irregularity vs stage-3 description. Render: render-rejudge.png from candidate.gltf (= rounds/stage-5.gltf).
