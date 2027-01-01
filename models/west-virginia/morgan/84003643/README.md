---
nrhp_ref: '84003643'
name: Sloat-Horn-Rossell House
state: west-virginia
county: morgan
city: Berkeley Springs
address: 415 Fairfax St.
gers_id: 06f82ef9-9e68-4ea8-9a04-203e1a68eded
overture_version: 2
status: finished
held_reason: null
lon: -78.225860775
lat: 39.62730515
eave_height_m: 4.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003643.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003643.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003643
anchor:
  lon: -78.225860775
  lat: 39.62730515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b2fd1aff748e53c0d22a44d14dd04340edfb2603768e53c0e09cb6eb4ad04340b3bb9b02748e53c0f2b1bb4049d04340ad5d24fe728e53c0e53f49264cd04340b2fd1aff748e53c0d22a44d14dd04340
  bbox:
  - -78.2259529
  - 39.6272355
  - -78.2257686
  - 39.6273748
publishable: true
footprint_problem: partial
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 84003643 — Sloat-Horn-Rossell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`,
`stage-6.gltf` (stage-6 = candidate, held pending independent re-judge;
stage 4 was the judge gate on stage 3, no geometry).

## Evidence

1879 Second Empire, board-and-batten siding, L-shaped square main block with smaller kitchen/servant extension, front basement with wide stairs to full-width front porch (standing-seam metal roof, columns with scroll brackets, ashlar-scored skirt), second story in patterned-shingle concave mansard with round-headed dormers (four north side, two paneled brick chimneys between), flatly sloped hip above with balustraded widow's walk, first-floor 2/2 sash with scrolled hoods and louvered shutters, dormer double casements, pilaster corner boards/entablature, main double-door entrance SW corner. Section 7 + Photos viewed (mansard dormers, porch, chimneys).


## Match decision

Top candidate score 34.5, dist 5.5 m, 132.4 m2 at NRHP/Wikipedia point kept; exact-name candidate score 25.0 is ~210 m SE, likely misnamed other building, NOT reassigned. Footprint may be main block only, extension/porch partial. Flagged partial.
Anchor = footprint ring vertex-mean (-78.225860775, 39.62730515),
never the NRHP point [-78.22589851199996, 39.62720960900003]. Footprint 132.4 m2,
dist 5.5 m, score 34.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Footprint problem: partial: main block only; exact-name candidate rejected as misplaced.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (board-batten), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 10.0 m. Eave 4.4 m first story / total 10.0 m mansard+hip from photo proportion; Overture height 5.21 m not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Independent judge (did not sculpt) scored stage 3
3.5/3.5/3.5/3.0/3.0 = 3.3, verdict HELD.
Largest discrepancy: Mansard is a plain steep hip without concave patterned-shingle read, chimneys are not between the four north dormers, and extension/porch extend beyond main-block-only footprint.
Stage 5 implements the judge's fix instructions below; the fixer did not
judge and has not re-judged. Held pending independent re-judge.

## Stage 5 fix (held, pending re-judge)

Plain steep hip replaced with a concave mansard built as stacked frustum rings (steep at the eave, shallower above) with patterned-shingle bands at the ring joints, on both main block and kitchen extension; paired paneled chimneys moved to between the four front/north dormers; round-headed (arched) dormers with trim heads on front, side and extension; first-floor shutters and scrolled-hood trim added. Extension trimmed (10.0 m to 9.2 m) and porch pulled in (7.6 m to 7.0 m). Footprint remains main-block-only and is flagged partial; a fuller footprint was not available.
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-5.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

Independent re-judge of stage 5 scored 3.5/3.5/3.5/3.5/3.0 = 3.40, verdict HELD: concave stacked-ring mansard with shingle bands, paired chimneys between four front dormers, arched dormer sash, shutters/hoods now modelled; but dormer caps were pyramids not round heads, the shingle pattern was token bands, and extension/porch still extended beyond the main-block-only footprint. Stage 6 implements those discrepancies below; the fixer did not judge and has not re-judged. Held pending independent re-judge.

## Stage 6 fix (held, pending re-judge)

Pyramid dormer caps replaced with round barrel heads on all dormers (four front, three side, one extension): segmented half-cylinder caps with a trim arch slice at the outer face over the arched sash, no pyramids remaining. Extra patterned-shingle courses added on the main and extension mansards following the concave profile. Extension trimmed 9.2 m to 8.4 m (walls, mansard rings, windows and its dormer moved in) and porch edge 7.0 m to 6.25 m toward the main-block footprint (model frame), with porch roof, fascia, brackets, columns, rail and steps moved in. The footprint remains main-block-only and is flagged partial; a fuller footprint was not available, so the trimmed extension/porch still project beyond it.
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-6.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

## Judge reviews

# JUDGE — 84003643 Sloat-Horn-Rossell House

Independent judge (did not sculpt). Evidence: cache-wv7 Text Section 7/Photos (1879 Second Empire board-and-batten, L plan square main+kitchen extension, full-width porch, patterned-shingle concave mansard round dormers—4 north with 2 chimneys between—hip+widow's walk); README, render.png and sculpt.py inspected (geometry not edited). Bar: mean>=3.5, none<3, footprint>=3. Regression/detail: window regularity and silhouette checked against evidence; no spire/statue-type substitution found beyond discrepancies below.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | See largest discrepancy; form checked against evidence/render/sculpt dimensions. |
| Openings/bays | 3.5 | Bay/opening rhythm checked in sculpt.py; render legibility as noted. |
| Features | 3.5 | Documented features present/absent as noted; token detail penalised. |
| Materials/color | 3.0 | Palette/texture checked against documented material; contrast/legibility as noted. |
| Footprint fit | 3.0 | Anchor/footprint match and model projection beyond outline checked in README/sculpt.py. |

Final scores: 3.5/3.5/3.5/3.0/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Mansard is a plain steep hip without concave patterned-shingle read, chimneys are not between the four north dormers, and extension/porch extend beyond main-block-only footprint.
footprintProblem: partial

Specific fix instructions:
- Model concave mansard profile/shingle band, place paired chimneys between north dormers, round dormer heads.
- Flag main-block-only footprint; trim extension/porch to evidence or obtain fuller footprint.

## Independent re-judge stage 5

Independent re-judge (did not sculpt/fix) stage 5: candidate.gltf byte-identical to rounds/stage-5.gltf; README/JUDGE/render/sculpt inspected; cache-wv7 Text Section 7/Photos evidence. Concave stacked-ring mansard with shingle bands, paired chimneys between four front dormers, arched dormer sash, shutters/hoods now modelled; but dormer caps are pyramids not round heads, shingle pattern is token bands, and extension/porch still extend beyond main-block-only footprint.
Bar: mean>=3.5, none<3, footprint>=3 (M/O/F/Mat/Foot).

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
footprintProblem: partial
