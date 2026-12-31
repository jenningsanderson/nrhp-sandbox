---
nrhp_ref: '82004315'
name: Alberts Chapel
state: west-virginia
county: calhoun
city: Sand Ridge
address: U.S. 119/33
gers_id: 579004a2-9ab9-484e-a7e4-5b345ad8eb1c
overture_version: 1
status: finished
held_reason: null
lon: -81.0613258875
lat: 38.806120525
eave_height_m: 4.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004315
anchor:
  lon: -81.0613258875
  lat: 38.806120525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000630333f0ed4354c0061d63dd2e674340a4518193ed4354c0d7fa22a12d6743401c9f24b8ec4354c00dfa77222d67434093ecc7dceb4354c054782ba62d674340ffd0cc93eb4354c029c5330d2f67434046216ef3eb4354c0ace5ce4c3067434016b13ed4ec4354c0db21b4d430674340cee737a7ed4354c0a6b2cd3230674340630333f0ed4354c0061d63dd2e674340
  bbox:
  - -81.0613976
  - 38.8060649
  - -81.0612535
  - 38.8061777
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004315 — Alberts Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` … `stage-5.gltf` (stage-4 = judged HELD candidate, stage-5 = candidate, pending re-judge).
Render in `render.png`.

## Evidence

1903 Alberts Chapel: octagonal frame church, vertical board-and-batten walls, tall narrow triangular-headed double-hung window centred on each octagon plane except rear pulpit segment, Latin-cross muntins, shallow bracketed eaves, each octagonal roof plane rising at medium pitch to an octagonal louvered belfry with battered base, diminutive octagonal belfry roof and soaring wooden finial, double-door entrance with transom, double-pedimented overdoor and small shed porch. Photo 1 viewed: white octagon, pointed windows, shingled octagonal roof, open belfry, cemetery around.

## Match decision

Top candidate score 57.5, Overture name exactly 'Alberts Chapel', 112 m2 octagonal footprint (8 vertices, 12.5x12.4 m) matching the octagonal plan - identity verified by name and form. No merge.
Anchor = footprint ring vertex-mean (-81.0613258875, 38.806120525),
never the NRHP point [-81.06133302199999, 38.80624510600006]. Footprint 111.6 m2,
dist 7.5 m, score 57.5, sources ['OpenStreetMap'],
name 'Alberts Chapel'. Second candidate: 47859587 score 17.9 area 48.3 name None.
Confidence: high. Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board-and-batten), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 9.8 m. Eave 4.4 m / total 9.8 m (finial) from single-story octagon + roof + belfry in Section 7/photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Fix round WV3a (stage-5, pending re-judge)

Applied JUDGE.md fix instructions (evidence re-checked in cache-wv3). Seven triangular-headed windows (rear pulpit segment only omitted; seventh beside entrance, placement inferred) rebuilt as dark sash with moulded casing, Latin-cross muntins and triangular hoods; belfry given dark louvred openings with slats on every face, battered base, slimmer roof/finial; wall height raised 3.9->4.4 m and roof overhang reduced toward photo proportion; horizontal clapboard replaced by vertical board-and-batten strips; eave brackets, double-pedimented overdoor (gouge-work omitted) and plaque (lettering excepted) added. Stage-5 = candidate.gltf (hash-verified); render.png regenerated. Verdict remains HELD pending independent re-judge; no self-judging.

## Judge reviews

# JUDGE — 82004315 Alberts Chapel

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photo 1 (rear/west elevation) in cache-wv3 (1903 octagonal frame church, vertical board-and-batten walls, tall narrow triangular-headed double-hung window centred on each octagon plane except the rear pulpit segment — seven windows — with moulded casing, triangular hoods and Latin-cross muntins, shallow bracketed eaves, octagonal medium-pitch roof planes to an octagonal louvered belfry with battered base, diminutive octagonal belfry roof and soaring wooden finial, double-door entrance with transom, double-pedimented overdoor with gouge-work and plaque, small shed porch); render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Octagonal walls, octagonal roof, belfry, belfry roof and finial all present; walls are low and the roof cone overhangs heavily, so the render reads squatter and more roof-dominated than Photo 1, and the belfry is a solid drum. |
| Openings/bays | 3.0 | Tall triangular-headed windows centred on planes, but only six windows are modelled against the documented seven, the gothic openings render as pale bowtie/triangle shapes, and Latin-cross muntins, moulded casing and triangular hoods are absent. |
| Features | 2.5 | Shed porch slab, steps and finial present; louvered belfry openings and battered base, eave brackets, double-pedimented overdoor, gouge-work and plaque are missing. |
| Materials/color | 3.0 | White walls and dark shingled roof family correct; horizontal clapboard texture contradicts the documented vertical board-and-batten, and belfry trim is plain cream with no dark louver read. |
| Footprint fit | 4.0 | Exact-name 112 m2 octagonal footprint; model prism uses the footprint vertices (12.5x12.4 m) so plan fit is excellent, entrance segment orientation inferred on the south plane. |

Final scores: 3.5/3.0/2.5/3.0/4.0 = 3.20
Verdict: HELD
Largest discrepancy: The belfry is a solid cream drum with no louvered openings or battered base, where the nomination and Photo 1 make the open louvered belfry the crowning feature; window count and shape also fall short of the seven triangular-headed windows.

Specific fix instructions:
- Cut dark louvered openings into each belfry face, add the battered base, and slim the belfry roof/finial proportions against Photo 1.
- Model seven tall triangular-headed windows with Latin-cross muntins, moulded casing and triangular hoods; fix the gothic opening geometry so it renders as a dark pointed sash, not pale triangles.
- Raise wall height/reduce roof overhang toward the photographed proportion, switch wall texture to vertical board-and-batten, and add eave brackets plus the double-pedimented overdoor and plaque (lettering excepted).
- Regression/detail pass: one-window-per-plane rhythm regular; silhouette finial/belfry present but solid-drum detail is a defect. No prior judged round.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv3 nomination Section 7/Photo 1 (82004315-1), sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf, hash-verified). Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (octagonal walls raised to 4.4 m, octagonal roof with reduced overhang, battered-base belfry, diminutive belfry roof and finial; roof/belfry still heavier than Photo 1); Openings/bays 3.5 (seven dark triangular-headed windows with moulded casing, Latin-cross muntins and triangular hoods, rear pulpit segment omitted, seventh beside entrance placement inferred); Features 3.5 (dark louvred belfry openings with slats on every face, eave brackets, shed porch, double-pedimented overdoor and plaque present, gouge-work omitted and brackets token); Materials/color 3.5 (white vertical board-and-batten strips and dark shingled roof now correct); Footprint fit 4.0 (112 m2 exact-name octagonal footprint vertices used, entrance orientation inferred). Regression: one-window-per-plane rhythm regular, belfry/finial silhouette correct, no solid-drum or pale-triangle window regression.

Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Roof and belfry still read heavier/larger against Photo 1's taller walls and diminutive louvred belfry, and the seventh window placement beside the entrance is inferred, though window count/form, louvres and board-and-batten are fixed.
footprintProblem: none
