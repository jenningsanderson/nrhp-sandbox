---
nrhp_ref: '76001348'
name: Latham House
state: north-carolina
county: washington
city: Plymouth
address: 311 E. Main St.
gers_id: 077b985c-a8fd-43fa-8b0c-01ce8ddaf219
overture_version: 2
status: finished
held_reason: null
lon: -76.74559912
lat: 35.86714068
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001348
  substitute_text: https://en.wikipedia.org/wiki/Latham_House
sculpt: sculpt.py
anchor:
  lon: -76.74559912
  lat: 35.86714068
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000905a7226b72f53c01db74e1201ef4140835ec99fb92f53c01e335019ffee414019dc20a4b82f53c0b5d084dcfbee4140f037352bb62f53c01f95acd4fdee4140905a7226b72f53c01db74e1201ef4140
  bbox:
  - -76.7457046
  - 35.8670612
  - -76.7454937
  - 35.8672202
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 766e66f3-59ae-4e73-8970-e506c9c48755 S3
  judge_agent: d681e7be-0eb7-4cf6-890e-73dad5124ae6 J3 independent (did not sculpt)
  fix_agent: 1da322f5-dc01-4fd6-93e5-ade96a44e5e4 F1
  rejudge_agent: 2c4c376b-6c3b-4b53-a257-d0d2d8bc8663 RJ1 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001348 — Latham House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement), `stage-5.gltf` (= candidate, judge fix). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized. Substitute NRHP summary (Wikipedia): c.1850 two-story 3x2-bay Greek Revival frame dwelling on high basement, cross-gable roof, hip-roofed wraparound porch, weatherboard. No photos viewed.

## Match decision

Named 'Latham House', score 45.6, dist 19.4 m, area 186.2 m2, margin 41.7. Footprint includes wraparound porch.
Anchor = footprint ring vertex-mean (-76.74559912, 35.86714068), never the NRHP point
(-76.74591033499996, 35.867208281000046).

## Model / stages / palette / heights

Stage1 high basement + two-story block, main gable + front cross gable; stage2 3-bay front, 2-bay sides; stage3 wraparound hip porch front/sides with columns, cornice, two chimneys (inferred), steps. White weatherboard assumed.
Heights eave 7.6 m / total 10.2 m (basis in sculpt.py SPEC note).
Gaps/inference flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

Stage 5 fix (judge J3, 3/4/2/3/2 HELD, largest discrepancy wraparound porch):
ANG 25.5->26.0 deg from polygon edges (15.2x12.2 m); main block inset to
11.4x10.3 m so main + 1.9 m wraparound porch fits the porch-inclusive
footprint exactly (was ~17.6x12.6 m); continuous porch roof over front and
both side decks (shed slopes meeting at corners); cross gable rebuilt at
main eave height with its gable triangle in the front wall plane, ridge
intersecting the main ridge; basement pale, chimneys brown-toned instead
of near-black accent. Regression vs stage-3: 3x2 bay rhythm unchanged and
regular, no ornament added. Awaiting re-judge.

## Judge reviews

# Judge review — 76001348 (independent judge J3, tranche-3; not the sculptor)

Scores: 3/4/2/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Wraparound porch is incomplete and oversized: side decks/columns have no porch roof (only the front hip strip is roofed), and main block plus porch extends to about 17.6x12.6 m against a 15.2x12.2 m footprint that already includes the porch.
footprintProblem: wrong-shape

Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass = mean>=3.5, none<3, footprint>=3).

Evidence: NPS PDFs are not-digitized placeholders; judged against README substitute NRHP summary and render. No photos viewed.
Massing/roof 3: high basement, two-story block and main gable are right, but the cross gable is a small floating wedge/prism on the front roof slope with no gable wall, not a convincing intersecting cross-gable mass. Openings/bays 4: documented 3x2 bays are regular on front/sides both floors; rear rhythm (three upper windows, door below, no lower windows) is invented. Features 2: hip-roofed wraparound porch is documented but only the front is roofed; side columns stand roofless in the render, and cornice/chimneys/steps are generic/inferred. Materials/color 3: white weatherboard is assumed, roof colour invented, basement and chimneys render very dark green-black rather than a documented foundation/chimney material. Footprint fit 2: identity is strong (named, score 45.6) and ANG 25.5 matches footprint edges at 26/116 degrees, but the main block was not inset for the porch, so the whole exceeds the polygon on sides/front.
Regression/detail check: window regularity and bay rhythm are clean, no overlapping openings; silhouette defect is the token cross-gable wedge and roofless side-porch columns, plus two inferred chimneys. Fix first: shrink/inset main block within footprint, roof the side porches as a continuous hip wraparound, and rebuild cross gable with a front gable wall.

## Independent re-judge RJ1 (stage-5; did not sculpt/judge/fix)

Final scores: 3.5/4/3.5/3/4.5 = 3.7
Final verdict: PASS
Verdict: PASS
Largest discrepancy: Colour, chimney count/positions and rear openings are invented (no photos), and the wraparound porch roof is three shed slopes rather than a true hip roof.
footprintProblem: none

Critique (massing/openings/features/materials/footprint): Massing 3.5 — high basement, two-story block inset to 11.4x10.3 m inside the porch-inclusive footprint, cross gable rebuilt at main eave height with its triangle in the front wall plane and ridge intersecting the main ridge; heights/proportions inferred. Openings 4 — documented 3x2 bays regular on front/sides both floors; rear rhythm invented. Features 3.5 — continuous roof now over front and both side porch decks with columns and steps; no porch rail, shed slopes only approximate the documented hip. Materials 3 — white weatherboard assumed, roof colour invented, basement now pale and chimneys grey-brown rather than near-black, but chimney material is not documented brick. Footprint 4.5 — overall 15.2x12.2 m matches the polygon extents at 26.0 degrees; named match, score 45.6.
Regression vs stage-3: no regression — bay rhythm unchanged and regular, roofless side columns and token cross-gable wedge fixed, no ornament added without evidence; silhouette now a proper cross gable, no statue/spire/dormer issues. Stage-3 and stage-5 renders viewed.
