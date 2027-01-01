---
nrhp_ref: '07001336'
name: Warner Robins Depot
state: georgia
county: houston
city: Warner Robins
address: 1st St.
gers_id: a2f32a01-aef3-4c33-930f-4d54d882a898
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.60013763
lat: 32.6201059
eave_height_m: 3.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001336
sculpt: sculpt.py
anchor:
  lon: -83.60013763
  lat: 32.6201059
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c88b9a46ae654c09c37a9c3654f404065ea645f68e654c00ec237a8584f40404864c4aa66e654c0e456f77e594f404065a2adef68e654c072cc689a664f40404c88b9a46ae654c09c37a9c3654f4040
  bbox:
  - -83.600259
  - 32.6198931
  - -83.6000163
  - 32.6203187
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001336 — Warner Robins Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 candidate; independent j-ga10 judged stage-3, same-agent re-judge 3.4 HELD (not independent); awaiting independent re-judge. See JUDGE.md.

## Evidence

1943-44 one-story rectangular brick passenger/freight depot, hip asphalt-shingle roof, 6/6 wood windows, freight/passenger doors with transoms, projecting office bay on rail (east) side, integral covered passenger concourse at south end on six paired brick columns, three large batten sliding freight doors at north end, paired 6/6 windows flanking waiting-room entrances, four-light fixed round windows, concrete loading platform. Photos 1-2 viewed (concourse/trackside, long low hip roof).

## Match decision

Chosen GERS `a2f32a01-aef3-4c33-930f-4d54d882a898` v2, score 39.7, dist 0.3 m,
area 468.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 39.7 (>=34), dist 0.3 m, margin 39.7; 46.1x10.2 m rectangle matches depot+concourse.
Anchor = footprint ring vertex-mean (-83.60013763, 32.6201059), never the NRHP point
(-83.60003197999998, 32.61997335500007). Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -74°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 3.9 m / total 6.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.56, 0.33, 0.25, 1], ROOF [0.35, 0.33, 0.32, 1],
ACCENT [0.85, 0.82, 0.74, 1], texture brick. Gaps/inference flagged in evidence
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama searches (250 m) returned 0 for the text-only/ambiguous sites checked
and were not used — NPS text/photos were the evidence (text-only where the
Photos PDF is a not-digitized placeholder, noted above).

## Stage 5 fix (f-ga10, local only)

Judge j-ga10 largest discrepancy addressed: freight doors enlarged to 3.6 m, paired 6/6 windows and round windows scaled up, darker brick. Saved `rounds/stage-5.gltf` (= candidate). Same-agent re-judge (not independent): 3/4/3/3/4 = 3.4, HELD. Remaining largest discrepancy: concourse roof still reads as separate wedge; office bay weak. footprintProblem: none. See JUDGE.md.

## Judge reviews

# Judge — 07001336 Warner Robins Depot

Independent judge j-ga10 (separate from sculptor), local only. Evidence: nomination
Section 7 text and Photos from cache-ga10 (text-only where the Photos PDF is a
not-digitized placeholder, noted in critique); candidate.gltf rendered with
pipeline/render_gltf_png.py plus a reverse-azimuth render, compared against evidence.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/3/3/2/4 = 3.0
Verdict: HELD
Largest discrepancy: openings are under-scaled and sparse against paired 6/6 windows, transomed doors and three large sliding freight doors; brick renders tan
footprintProblem: none

Long low hip-roofed rectangle (46.1x10.2 m footprint), integral south concourse on paired columns and loading platform match Photos 1-2 and Section 7 in massing. The concourse roof reads as a separate wedge, the projecting office bay is weak, round windows are barely legible, and freight doors lack scale. Regression/detail: opening rhythm regular, no invented dormers/signage/chimneys; silhouette correct but elevation detail thin.

## Stage-5 re-judge — f-ga10 (same agent as fixer, NOT independent)

Fix applied: freight doors enlarged to 3.6 m, paired 6/6 windows and round windows scaled up, darker brick. Rendered candidate.gltf (= rounds/stage-5.gltf) with pipeline/render_gltf_png.py and compared against cache-ga10 evidence / prior j-ga10 critique. Regression/detail: no new floating elements seen in render; regular windows stay regular.

Scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: concourse roof still reads as separate wedge; office bay weak
footprintProblem: none

## Independent re-judge — rj-ga10 (separate from sculptor and fixer, local only)

Evidence: cache-ga10 nomination Section 7 text + Photos (text-only where Photos PDF is not-digitized placeholder, noted below); candidate.gltf verified identical to rounds/stage-5.gltf, rendered with pipeline/render_gltf_png.py plus reverse-azimuth render, compared vs evidence and rounds/stage-3.gltf for regression. Rubric: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean >= 3.5, none < 3, footprint >= 3.

Final scores: 3/4/3/2/4 = 3.2
Verdict: HELD
Largest discrepancy: concourse roof reads as separate wedge and brick renders tan; projecting office bay weak
footprintProblem: none

Long low hip-roofed rectangle, integral concourse on paired columns, platform and footprint match Photos 1-2; stage-5 enlarged freight doors, paired 6/6 and round windows vs stage-3. Long elevation still sparse, freight-door X bracing crude, brick tan not red. Regression/detail: rhythm regular, no invented dormers/signage/chimneys; silhouette correct.
