# Western Life Insurance Company Helena Branch Office — NRHP 12000784 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `f694e3dd-9961-4e0a-b44a-28711f529ed7`
- Anchor (sculpt origin): lon -112.04095275555557, lat 46.59371322222222 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 4.3 m, total 7.2 m. One-story eave 4.3m (Overture ML 4.49m); two-story 7.2m by photo ratio (inferred). Index total 7.35m.
- Materials: Norman orange/yellow brick, pink granite veneer (roof material), turquoise panels/glass (accent), aluminium/ceramic trim.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000784.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000784.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000784

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "one-and-two-story building with a T-shaped footprint and a flat roof"
> "one-story, rectangular form that abuts a two-story rectangular form near the center point of its long face"
> "Deep eaves with a sloped soffit shelter this curtain wall"
> "polished pink granite veneer that wraps around the building, encasing roughly the easterly third of the wing on the south facade"
> "curtain wall on the one-story wing has three bays with a 4-5-4 vertical fenestration pattern"
> "central ribbon window with a slightly blue tint, and a row of turquoise insulated metal panels above and below"
> "concrete screen wall on the south facade of this wing at the second level encloses a secondary entry"

## Improvements by stage

Stage 1 T massing + flat roofs/deep eave. Stage 2 segmented curtain walls, granite veneer, north piers/spandrels, entry vestibule, sign panel. Stage 3 screen-block wall, exterior stair, penthouse, address panel.

## Gaps / labelled inference

- Sign/logo lettering represented as panels only; ceramic tile speckle simplified.
- Curtain 4-5-4 rhythm approximated by 12 modules; rooftop penthouse photo-inferred.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Sloped-wedge read removed: both wings given subdivided flat roof deck panels, deep eave fascia bands and sloped soffits (E+W stem); curtain wall restored as explicit 4-5-4 pattern (13 modules with group piers between 4|5|4 and spandrel/ribbon separation bands); pink-granite wrap extended across south face, east end and north return with panel joints; photo-inferred rooftop penthouse removed in stage 5. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
