---
nrhp_ref: '77000462'
name: Kootenai County Courthouse
state: idaho
county: kootenai
city: Coeur d'Alene
address: 501 Government Way
gers_id: 3393157f-2636-43f6-a30a-60e87be3c32c
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.78686988
lat: 47.6772607
eave_height_m: 10.4
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000462
sculpt: sculpt.py
anchor:
  lon: -116.78686988
  lat: 47.6772607
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bb9866ba57325dc026c45c52b5d64740b83b6bb75d325dc09d6a8885b5d647403bd56bc45d325dc00a4158d7b2d6474060f93dfb5b325dc093c83ec8b2d647403075a1035c325dc07026a60bb1d647402ff603c35e325dc0b71a2323b1d6474029f114cd5e325dc0002f7df9aed64740f5b814fc5b325dc0247b29e1aed64740dd8d4f125c325dc0a90fc935aad647405cbe3fef57325dc03ea18d12aad64740bb9866ba57325dc026c45c52b5d64740
  bbox:
  - -116.7870362
  - 47.6770652
  - -116.7866045
  - 47.6774146
publishable: true
footprint_problem: none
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

# 77000462 — Kootenai County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

buff brick Georgian Revival courthouse, two-story symmetrical raised basement balancing three-bay wings, terra-cotta ornament, Palladianesque round-arched second windows, story-and-half portico two Roman Doric columns entablature triglyph/metope frieze balustered balcony, cutstone/terra-cotta band, brick pilasters terra-cotta arches, parapet with Idaho seal above cornice. Photo front east.

## Match decision

named Kootenai County Courthouse dist5.9m; main east block + west rear protrusion in outline.
Anchor = footprint ring vertex-mean (-116.786869880, 47.677260700), never the NRHP point
(-116.78653234499996, 47.67722364900004). Overture 2026-12-16.0, GERS 3393157f-2636-43f6-a30a-60e87be3c32c v2,
score 59.1, dist 5.9m, area 891.1m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 90deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 10.4 m / total 11.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.69, 0.56, 0.41, 1], roof [0.36, 0.34, 0.31, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: seal simplified disc; roof behind parapet inset low. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Story-and-half portico at scale: Roman Doric columns r0.44 with bases/capitals, deep entablature with triglyphs, balustered balcony (rails front+sides) above; rear protrusion hipped with window bays on all faces (was blank slab); front pilasters added.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Stage-6 fix (judge HELD round)

Tall cream parapet/dark inset roof slab removed: low brick parapet (0.45m) with stone coping only, low panelized hip tucked behind; raised cutstone basement as walls, brick pilasters with terra-cotta caps only. Portico/balcony enlarged (columns r0.52, triglyph entablature, balcony slab/fascia, baluster rails front+sides to 8.5m) so balcony reads above entrance; Idaho seal disc enlarged above coping. Panelized walls/roofs; openings proud pale frames, dark glazing. Wall buff brick [0.72,0.59,0.44] over light brick texture.
`rounds/stage-6.gltf` = `candidate.gltf` (byte-identical, clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged, footprintProblem: none). Render-verified vs stage-5, no regression (openings same count/wider, nothing floating). Awaiting independent re-judge; JUDGE.md unchanged. Status held.

## Stage-7 fix (stage-6 re-judge HELD round)

Parapet raised (0.95m brick, coping top 11.52m) and hip roof inset 2.65m/lowered (ridge 11.4m, below coping) over flat deck — parapet hides roof from street; Idaho seal now light trim medallion on parapet face (y10.7–11.8 = TOTAL), dark accent disc removed; raised-basement windows front/sides/rear; rear main-block openings aligned with documented front bay rhythm (5 bays). `rounds/stage-7.gltf` = `candidate.gltf` byte-identical, clean no-args sculpt.py reproduction verified, FOOTPRINTS ring-mean anchor unchanged, footprintProblem: none. Render-verified front/rear/plan (z-buffered, texture-aware). Awaiting final re-judge; JUDGE.md scores unchanged. Status held.

## Judge reviews

Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Story-and-half portico/balcony reduced to thin canopy; blank rear protrusion slab
footprintProblem: none
Final scores: 3/3.5/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Tall cream parapet and inset dark roof slab dominate; balustered balcony barely reads above portico
footprintProblem: none

Stage-6 re-judge (independent): Enlarged Roman Doric portico and balustered balcony now read above the entrance and buff-brick arched-window facade is correct, but the low parapet is overwhelmed by a full-width grey hip-roof slab rising above the cornice where the photo shows parapet (with seal) hiding the roof; the Idaho seal renders as a dark cross-like disc on that roof slope, raised-basement windows are absent, and the rear main-block wall is blank.
Final scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Grey hip-roof slab dominates above the low parapet with the seal as a dark disc on its slope, vs parapet-and-seal facade in photo.
footprintProblem: none
Stage-7 fix applied (fixer, scores/verdict above unchanged): parapet raised to 0.95m brick + stone coping (top 11.52), hip roof inset 2.65m behind parapet face with ridge lowered to 11.4 (below coping) over a flat deck, so parapet hides roof in street elevations; Idaho seal is now a light trim medallion disc on the parapet face (y10.7-11.8, no accent geometry above y9.4); raised-basement windows added front/sides/rear under the bays; rear main-block openings added aligned with the documented front bay rhythm (5 bays, bay behind rear protrusion omitted). rounds/stage-7.gltf = candidate.gltf byte-identical, no-arg sculpt.py reproduction verified, render-verified front/rear/plan. Awaiting final re-judge.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Balcony slab and railing occlude the lower halves of the central arched windows, and the seal medallion is small and squarish versus the round seal in the photo.
footprintProblem: none
Stage-7 final re-judge (independent, z-buffered texture-aware renders front/oblique/rear/sides/plan + glTF inspection): parapet now hides the roof in street elevations (roof ridge y11.4, inset to x<=16.5 above y10.5 versus parapet face x19.15 with coping above; grey deck visible only from high oblique inside the parapet), the Idaho seal is a light trim medallion on the parapet face (y10.7-11.8, proud at x19.10-19.45) with no accent geometry above y9.4 so no dark disc on the roof slope, raised-basement windows are present front, sides and rear, and rear main-block openings flank the hipped rear protrusion in the documented bay rhythm rather than a blank wall. Buff-brick rendered colour, arched upper and rectangular lower windows, pilasters, band moulding and the columned portico with balustered balcony all read against the nomination photo and text.
