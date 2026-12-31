---
nrhp_ref: '79003306'
name: Grant County Courthouse
state: west-virginia
county: grant
city: Petersburg
address: Virginia Ave.
gers_id: 7e28c595-c726-4e6b-804a-32083911763d
overture_version: 3
status: finished
held_reason: null
lon: -79.12084389166667
lat: 38.99287591666667
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003306
anchor:
  lon: -79.12084389166667
  lat: 38.99287591666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000071636996bac753c0cc608c48147f434065451ed2b9c753c079904369147f4340ee563b2fbac753c058ef26ae197f434000bf901fbbc753c07003e385197f43402f5a3629bbc753c05e7e4c101a7f4340343f4860bdc753c0abed81b1197f4340bdc62e51bdc753c0db5db1d0187f4340bd7e77e1bdc753c0946934b9187f4340938c9c85bdc753c0eac1ee85137f4340c313d5b6bcc753c0c07053a8137f4340d539abaabcc753c0fc4685fb127f4340d06ba285bac753c05bd9f456137f434071636996bac753c0cc608c48147f4340
  bbox:
  - -79.1209644
  - 38.9927668
  - -79.1207166
  - 38.9929829
publishable: true
footprint_problem: see match decision
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003306 — Grant County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, fix round after stage-4 judge, pending re-judge).

## Evidence

Neo-Classical brick courthouse: 3 rectangles, taller 3-bay centre, lower single-bay wings projecting forward, 2-story pedimented front portico with 4 Corinthian fluted columns, hip roofs elsewhere, double windows in 1909 wings, brick quoins, jackarches/keystones, centre double-door, 2nd-floor doors + balcony across front, corbel-capped chimneys, central lowered cupola. Photo rear: brick 2-story centre + lower wing, tall sash.

## Match decision

Point-in-footprint score 90, 412 m2; identical NRHP point also claimed by Hermitage Motor Inn 86000776 - footprint form (centre+wings+portico) is the courthouse, Hermitage flagged wrong. 1960s SW cinder addition included in trace, modelled low.
Anchor = footprint ring vertex-mean (-79.12084389166667, 38.99287591666667),
never the NRHP point [-79.12078806399995, 38.99291942900004]. Footprint 411.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 11.0 m from nomination
description + photo proportion; Overture height 5.65965461730957 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix round (WV4a HELD)

Applied JUDGE.md fix instructions: true triangular pediment + tympanum over four columns, centre raised above wings, front balcony with second-floor doors incl. angle doors, rooftop maze replaced by small lowered cupola, quoins, jackarch/keystone trim. `rounds/stage-5.gltf` = `candidate.gltf`; render `rounds/render-stage-5.png`. Status remains held pending independent re-judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 79003306 Grant County Courthouse

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (Neo-Classical brick courthouse, three rectangles, taller 3-bay centre, lower single-bay wings projecting forward, 2-story pedimented portico with four Corinthian fluted columns, hip roofs elsewhere, double windows in 1909 wings, quoins, jackarches/keystones, centre double door, second-floor doors and balcony across front, corbel-capped chimneys, central lowered cupola), rear photo (brick centre plus lower wing, tall sash, low SW addition), render-79003306.png inspected; geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Centre/wings/portico present; centre-vs-wing height step muddled and roofs read as overlapping dark slabs. |
| Openings/bays | 3.0 | Tall/double sash present; balcony and second-floor front doors not readable, jackarch/keystone detail absent. |
| Features | 2.5 | Four columns present but pediment is a flat slab with no pediment triangle; cupola reads as a red rooftop maze, not a lowered cupola. |
| Materials/color | 3.5 | Red brick and dark roof correct; quoins/trim contrast weak. |
| Footprint fit | 3.5 | Score-90 point-in-footprint 411.6 m2 centre+wings+portico form converges; 1960s SW addition included in trace. |

Final scores: 3.0/3.0/2.5/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: The dominant pedimented portico has no pediment and the central cupola is an unrecognisable rooftop mass, losing the Neo-Classical identity.

Specific fix instructions:
- Build true triangular pediment over four columns, restore centre taller than wings, add front balcony with second-floor doors.
- Replace rooftop maze with small central lowered cupola; add quoins and jackarch/keystone trim.
- Regression/detail pass: bay rhythm regular, no irregular-window regression; cupola is not a tower/spire. No prior judged round.

footprintProblem: SW 1960s addition included in 411.6 m2 trace; identical NRHP point also claimed by 86000776 (flagged wrong there)

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv4 nomination Section 7/photos, rounds/render-stage-5.png. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (taller 3-bay centre, lower forward wings and portico now read, hip roofs still heavy); Openings/bays 3.5 (tall/double sash, front balcony and second-floor doors present, jackarch/keystone token); Features 3.5 (true triangular pediment over four columns, small lowered central cupola replacing rooftop maze, quoins readable); Materials/color 3.5 (red brick/dark roof correct, trim contrast improved); Footprint fit 3.5 (411.6 m2 centre+wings+portico converges). Regression: bay rhythm regular, cupola is not a tower/spire.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Hip roofs remain heavy dark slabs and jackarch/keystone detail is token, though pediment/portico identity is restored.
footprintProblem: SW 1960s addition included in 411.6 m2 trace; identical NRHP point also claimed by 86000776 (flagged wrong there)
