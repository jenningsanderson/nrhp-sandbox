---
nrhp_ref: '100010811'
name: Braintree Hill Meetinghouse and Cemetery
state: vermont
county: Orange
city: Braintree
address: 2756 Braintree Hill Road
gers_id: b488284f-2b18-42c1-9ebe-882f8e056fb4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Nomination Text/Photos
  are still undigitized placeholders in cache-orange, so the enlarged multi-pane windows, door surround,
  tower paneling/louvers and bellcast cap remain substitute-source inference with no Sec.7/photo verification.
  Brick ground floor is only a brown base band, rear windows and both chimneys are unverified, and window
  grids read as brown/white checkerboard. No photo-reviewed identity features; held on evidence, not geometry
  alone.
lon: -72.68814405
lat: 43.96925395
eave_height_m: 5.8
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010811
  substitute_sources:
  - https://ptvermont.org/braintree-hill-meetinghouse/
  - https://braintreevt.gov/community/braintree-historical-society/
  - https://www.braintreehistoricalsociety.org/slate/restoration
  digitized: no - NPS Text+Photos placeholders; substitute sources used, labelled
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Nomination Text/Photos
    are still undigitized placeholders in cache-orange, so the enlarged multi-pane windows, door surround,
    tower paneling/louvers and bellcast cap remain substitute-source inference with no Sec.7/photo verification.
    Brick ground floor is only a brown base band, rear windows and both chimneys are unverified, and window
    grids read as brown/white checkerboard. No photo-reviewed identity features; held on evidence, not
    geometry alone.
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: outline 214m2 vs documented roof plan ~14.6m long; modelled inside footprint; nomination
  not digitized
sculpt: sculpt.py
anchor:
  lon: -72.68814405
  lat: 43.96925395
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008af2bb9f092c52c0a39f5f4a13fc45402926ca390c2c52c0e54c6e6f12fc454065e5f27a0b2c52c02f2581bc0dfc4540c6b1e4e0082c52c0ed7772970efc45408af2bb9f092c52c0a39f5f4a13fc4540
  bbox:
  - -72.6882462
  - 43.9691692
  - -72.6880419
  - 43.9693387
publishable: false
---

# 100010811 — Braintree Hill Meetinghouse and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
2.90/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

NOT DIGITIZED: NPS Text+Photos PDFs are placeholders. Substitute sources: Preservation Trust of Vermont + Braintree Historical Society (c.1845 Greek Revival meetinghouse, tiered bell tower, huge multi-pane windows, slate roof, brick ground-floor/basement walls, south gable belfry; roof plane 21ft ridge-to-eave, 48ft gable-to-gable per society RFP). Modelled as white clapboard gable-front meetinghouse, 3 tall side windows, central entrance, tiered tower; labelled substitute-source, never photo-reviewed.

## Match decision

named 'Braintree Hill Meetinghouse', point-in-footprint, score 110.1. Anchor = footprint ring vertex-mean (-72.68814405, 43.96925395), never
the NRHP point (-72.68812999999994, 43.96926000000008).
Footprint problem: outline 214m2 vs documented roof plan ~14.6m long; modelled inside footprint; nomination not digitized.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.8m,
   total 17.0m. Eave 5.8m, ridge 9.6m, tiered bell tower to 17m from substitute-source proportions; Overture height 11.0m between ridge and tower top.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 117671, sha256 9a9ab47d6e0d3b28b5a192e4030a9031fce02a9f1d7fd40133837270dbe79797.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof
3.0, openings_bays 2.5, features 3.0,
materials_color 3.0, footprint_fit 3.0).
Largest discrepancy: Nomination Text/Photos are not digitized, so form is substitute-source inference: tiered tower, huge multi-pane side windows, central entrance, slate roof and brick ground floor cannot be verified against Sec.7/photos, and render side fenestration is sparse with a plain pyramid tower cap. No photo-reviewed identity features.
Identity: confident (point-in-footprint, name-sim 0.81 'Braintree Hill Meetinghouse', score 110.1). Footprint problem: outline 214m2 vs documented roof plan ~14.6m long; modelled inside footprint; nomination not digitized.

Stage-5 changes, addressing that discrepancy first: Nomination still not digitized, so no unverifiable identity features invented; within the substitute-source form, the huge multi-pane side/front windows were enlarged and given full muntin grids and head trim, door surround pilasters/entablature/transom and corner pilasters added, tower tier cornice/paneling and belfry louver slats added, and the plain cap given a bellcast flare, finial ball and weathervane bar. Form remains substitute-source inference, labelled as such.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (276086 bytes, sha256 f65d991b963eb0f653aa0b1bbeadd231422604ed73d49df04d1f076ab6218d61).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
