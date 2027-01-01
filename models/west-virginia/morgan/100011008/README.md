---
nrhp_ref: '100011008'
name: Nixon, Senator P. E., House
state: west-virginia
county: morgan
city: Paw Paw
address: 40 Winchester Street
gers_id: be959f2d-a92e-4ffd-b422-18a8bcecb464
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -78.45768050000001
lat: 39.53410905
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011008.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011008.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011008
anchor:
  lon: -78.45768050000001
  lat: 39.53410905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005c4299a14c9d53c017a0c8ee5dc44340f7370df64b9d53c07267cb5e5bc44340cf7fb4a4489d53c04d9f1d705dc44340348a4050499d53c0f3d71a0060c443405c4299a14c9d53c017a0c8ee5dc44340
  bbox:
  - -78.4578022
  - 39.5340384
  - -78.4575588
  - 39.5341797
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011008 — Nixon, Senator P. E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`,
`stage-6.gltf` (stage-6 = candidate, held pending independent re-judge;
stage 4 was the judge gate on stage 3, no geometry).

## Evidence

NOT-DIGITIZED: NPS Text and Photos PDFs are 1965-byte placeholders. Substitute nomination form via WV SHPO: 1909 Queen Anne, 2-story red brick ~3000 SF on raised concrete foundation at Winchester/Lee corner, wraparound covered porch on two street elevations, each street facade has 2-story three-sided bay capped with gable finished in white fishscale wood shakes, entries on both streets. Roof form/sash rhythm INFERRED from Queen Anne type, labelled.
Substitute: WV SHPO nomination form text (Queen Anne, wraparound porch, fishscale bay gables, dual entries).

## Match decision

Top candidate score 90.0, point-in-footprint, 174.8 m2 incl. porch trace. Accepted.
Anchor = footprint ring vertex-mean (-78.45768050000001, 39.53410905),
never the NRHP point [-78.45763299999999, 39.53408900000005]. Footprint 174.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Footprint problem: partial: porch trace in footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.6 m. Eave 7.0 m / total 10.6 m from two stories + Queen Anne gables; Overture height 4.84 m not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Independent judge (did not sculpt) scored stage 3
3.5/3.0/3.5/3.5/3.0 = 3.3, verdict HELD.
Largest discrepancy: Bay side sash are missing (only front bay windows modelled), wraparound porch reads as small corner fragments in render, and porch/bays extend well beyond porch-trace footprint.
Stage 5 implements the judge's fix instructions below; the fixer did not
judge and has not re-judged. Held pending independent re-judge.

## Stage 5 fix (held, pending re-judge)

NOT-DIGITIZED NPS PDFs (cache-wv7 placeholders); WV SHPO substitute form is the evidence, hip roof/sash inferred and labelled unverified against a photo. Three sash per bay per floor now modelled (front plus both angled faces, both street bays); both wraparound porch runs made continuous with fascia, brackets, columns and rails on both runs including the corner, and steps at both street entries. Porch deck/roof and bay projection trimmed toward the porch-trace footprint (porch edge 7.4 m to 6.9 m, bay face 8.2 m to 7.9 m in model frame); the remaining projection is documented porch/bay overhang beyond the trace, footprint_problem partial.
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-5.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

Independent re-judge of stage 5 scored 3.5/3.5/3.5/3.5/3.0 = 3.40, verdict HELD: three sash per bay per floor and continuous wraparound porch now modelled; remaining porch/bay overhang beyond the porch-trace footprint and unverified hip roof keep it below bar. Stage 6 implements that discrepancy below; the fixer did not judge and has not re-judged. Held pending independent re-judge.

## Stage 6 fix (held, pending re-judge)

Porch and bays trimmed further to the porch-trace footprint: north porch deck edge 6.9 m to 6.15 m, east porch deck edge 8.1 m to 7.75 m, north bay face 6.3 m to 5.85 m, east bay face 7.9 m to 7.45 m (model frame), with porch roofs, fascia, brackets, columns, rails, steps, bay sash and fishscale gable caps all moved in to the trimmed edges; both wraparound runs stay continuous with dual street entries and three sash per bay per floor. The main wall itself sits at the trace edge, so a documented porch/bay overhang beyond the trace remains and footprint_problem stays partial; the hip roof remains inferred and unverified against a photo (NPS PDFs not digitized, WV SHPO substitute form is the evidence).
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-6.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

## Judge reviews

# JUDGE — 100011008 Nixon, Senator P. E., House

Independent judge (did not sculpt). Evidence: cache-wv7 NPS PDFs not-digitized; WV SHPO substitute form in README (1909 Queen Anne 2-storey red brick, wraparound porch two street elevations, 2-storey 3-sided bays with white fishscale gables, dual entries); roof/sash inferred; README, render.png and sculpt.py inspected (geometry not edited). Bar: mean>=3.5, none<3, footprint>=3. Regression/detail: window regularity and silhouette checked against evidence; no spire/statue-type substitution found beyond discrepancies below.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | See largest discrepancy; form checked against evidence/render/sculpt dimensions. |
| Openings/bays | 3.0 | Bay/opening rhythm checked in sculpt.py; render legibility as noted. |
| Features | 3.5 | Documented features present/absent as noted; token detail penalised. |
| Materials/color | 3.5 | Palette/texture checked against documented material; contrast/legibility as noted. |
| Footprint fit | 3.0 | Anchor/footprint match and model projection beyond outline checked in README/sculpt.py. |

Final scores: 3.5/3.0/3.5/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Bay side sash are missing (only front bay windows modelled), wraparound porch reads as small corner fragments in render, and porch/bays extend well beyond porch-trace footprint.
footprintProblem: partial

Specific fix instructions:
- Add three sash per bay per floor on angled faces; make both porch runs continuous with columns/rail and dual entries legible.
- Trim porch/bay projection to footprint trace or document overhang; verify hip roof vs Queen Anne gables from photo.

## Independent re-judge stage 5

Independent re-judge (did not sculpt/fix) stage 5: candidate.gltf byte-identical to rounds/stage-5.gltf; README/JUDGE/render/sculpt inspected; cache-wv7 NPS PDFs not-digitized labelled, WV SHPO substitute form evidence, hip/sash inferred. Three sash per bay per floor on angled faces and continuous wraparound porch with columns/rails/fascia/dual steps now modelled; remaining porch/bay overhang beyond porch-trace footprint and unverified hip roof keep it below bar.
Bar: mean>=3.5, none<3, footprint>=3 (M/O/F/Mat/Foot).

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
footprintProblem: partial
