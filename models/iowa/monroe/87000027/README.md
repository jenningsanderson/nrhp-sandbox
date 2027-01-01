---
nrhp_ref: '87000027'
name: Jenkins, Dr. George A., House
state: iowa
county: Monroe
city: Albia
address: 223 S. C St.
gers_id: 65742165-2f93-4f9b-8454-4cbc69b5a3df
status: held
verdict: held
held_reason: "independent re-judge stage-5 below bar (mean 3.14); too-small assumptive footprint excludes wings; cobblestone cladding still flat"
lon: -92.8124545
lat: 41.02428
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000027
quality:
  verdict: held
  score: 3.14
  mean: 3.14
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.2, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: "independent re-judge stage-5 below bar (mean 3.14); too-small assumptive footprint excludes wings; cobblestone cladding still flat"
  review_status: "independent re-judge stage-5 (not sculptor), 2026-12-31"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.8124545
  lat: 41.02428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000787e5182fe3357c0cdcb61f71d83444000000000003457c0cdcb61f71d83444000000000003457c09a266c3f19834440787e5182fe3357c09a266c3f19834440787e5182fe3357c0cdcb61f71d834440
publishable: false
---

# 87000027 - Jenkins, Dr. George A., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, candidate; stage 4 was the judge gate, no model). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos. No generic generator, no photo textures, no Mapillary used. Index/county README not touched. Status **held**, verdict **held**, held pending independent re-judge after the stage-5 fix; scores above are the stage-3 independent judge's, unchanged until re-judged.

## Evidence

1926 Tudor Revival (largest/best preserved in Albia), symmetrical 2.5-story, faces due east, main block approx 42x32 ft gable roof composition shingle, slightly projected gabled entrance centred on eave side with rounded pediment, Roman Doric columns, sidelighted door, half-timbering, gable dormers, exposed rafter ends, hand-set cobblestone-in-concrete cladding over balloon frame, cast-concrete watertable/foundation scored as stone; rear cross-gabled wing, south 2-story flat-roof solarium (casements paired E/W, band of seven south, cast-concrete panels), north 2-story stepped wing den/breakfast + bath/balcony, 12/1 double-hung often banded in threes, two chimneys (back-to-back fireplaces + furnace NW). Matching garage NW separate, not modelled. Photos looking west/NW: east facade, 2 dormers, centre half-timbered gablet, solarium south, garage north.

## Match decision / footprintProblem

footprintProblem: **too-small**. Matched GERS `65742165-2f93-4f9b-8454-4cbc69b5a3df` v4 retained (see Gaps). FOOTPRINTS in sculpt.py carries gersId/version/outline; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows at nomination bay counts.
3. Materials/refinement: bands/cornice/water table, texture and wall colour.
4. Judge gate: independent judge below bar (see JUDGE.md); no geometry change.
5. Stage-5 fix (judge largest discrepancy: footprint truncation + half-timber/cobblestone legibility): centre gablet half-timbering expanded (five uprights, two rails, stepped diagonal braces, barge trim), half-timber added to east dormer fronts and north-wing gable; cobblestone corner quoins and solarium cast-concrete panel joints added; rounded pediment rebuilt as an arch panel on an entablature over the Doric columns; unevidenced west dormer pair removed (east pair retained). Too-small footprint unchanged; assumptive match retained as judge-verified probable. Candidate = stage 5.

## Palette / heights

Eave 6.8 m, total 11.2 m (nomination dimensions where given, else photo proportion).

## Gaps

- Assumptive match (22.2 m, score 17.8): ML footprint 7.6x15.9 m matches main-block orientation (facade east) but is narrower than 42x32 ft main block and excludes solarium/north/rear wings - too-small; wings modelled extending beyond footprint per nomination. Identity should be verified by independent judge/coordinator against neighbouring candidates. Half-timber/cobblestone texture tokenised.
- Independent re-judge of the stage-5 candidate still owed; scores above are the stage-3 independent judge's and do not yet reflect the fix round.

## Re-Judge — stage 5 (independent, 2026-12-31)

Independent re-judge agent (not the sculptor; session 9b845ff4-22ff-4c80-bb98-956ed90c320a), Iowa W3-10. Evidence: `render.png` stage-5 render (candidate.gltf verified byte-identical to `rounds/stage-5.gltf` by sha256) vs NPS nomination text/photos from cache only (no new NPS fetch, no Overpass), README/JUDGE.md stage-3 scores and stage-5 fix description. No sculpt edits made by judge.

Scores (massing_roof / openings_bays / features / materials_color / footprint_fit): 3.5 / 3.5 / 3.5 / 3.2 / 2.0 — mean 3.14. Pass bar mean ≥3.5, none <3, footprint_fit ≥3: **FAIL — held, ships with quality noted, publishable false**. footprint_problem: too-small.

Stage-5 fix verified: expanded centre-gablet half-timbering (uprights/rails/diagonal braces/barge), half-timber dormer fronts and north-wing gable, cobblestone corner quoins, solarium panel joints, arch pediment on entablature over Doric columns, unevidenced west dormers removed. Regression/detail: symmetrical east facade, banded 12/1-type openings and two east dormers match photos, no regression; cobblestone-in-concrete still reads as flat taupe except quoins. Footprint 7.6x15.9 m remains narrower than 42x32 ft main block and excludes solarium/north/rear wings modelled beyond it, fit 2.0/too-small. Largest discrepancy: footprint truncation, then cobblestone texture. Next: verify identity/rematch footprint; add cobblestone relief.
