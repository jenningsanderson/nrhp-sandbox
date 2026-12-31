---
gers_id: d16ba4d7-8676-4065-8955-bff2c535e353
overture_version: '4'
footprint_problem: assumptive
status: finished
held_reason: null
eave_height_m: '6.0'
total_height_m: '9.8'
lon: '-107.602264675'
lat: '38.864942400000004'
anchor:
  lon: -107.602264675
  lat: 38.864942400000004
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001110 — Mathews House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (SE corner + east facade))

Two-story brick house irregular plan, sandstone foundation, cross-gabled wood-shingle roof with finials. East main entry via polygonal porch with conical turret roof in the L junction of north/east wings, turned posts/spindled balusters. Large east picture window stone lintel/sill, north two-story projecting gabled bay with three windows, ocular windows, A.D. 1901 stone, fishscale gable. Wraparound porch north/west/south.

## Match decision

ASSUMPTIVE: top candidate is a 21.1×6.3 m diagonal strip (score 29.7) inconsistent with house plan, rejected. Chosen 15.1×12.0 m candidate at 23.6 m fits two-story house; barn/outbuildings southwest are other resources. Flagged identity check.
Chosen GERS `d16ba4d7-8676-4065-8955-bff2c535e353` v4, score 16.4, dist 23.6 m,
area 181 m², sources Microsoft ML Buildings, Overture height 3.8913516998291016.
Anchor = footprint ring vertex-mean (-107.602264675, 38.864942400000004), never the NRHP point [-107.60188803499994, 38.86492260700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.0×12.0 m block (u at 0.0°, front E), cross-gable 2-story block + conical porch turret.
2. Openings/features: stone-trimmed sash, picture window, ocular bay windows.
3. Refinement: wraparound porch, finials, gable bay.

Heights eave 6.0 m / total 9.8 m — Eave 6.0m/total 9.8m photo; Overture 3.89m low.
Gaps/inference: Irregular L plan simplified; barn not modelled. Mapillary not used.

## Judge reviews

# Independent judge — delta/04001110

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Irregular L-plan and wraparound porch simplified; conical porch turret present but porch/bay rhythm coarse vs photo.
footprintProblem: assumptive: strip rejected, house-size candidate chosen; identity not independently confirmed
Pass bar: mean>=3.5, no category<3, footprint>=3.
