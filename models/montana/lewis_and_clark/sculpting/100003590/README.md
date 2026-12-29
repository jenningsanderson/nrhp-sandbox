# Lyman-Neel Residence — NRHP 100003590 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `cb88f821-2d7f-403a-9548-6daec941b387`
- Anchor (sculpt origin): lon -112.03310048125, lat 46.58725265 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 6.1 m, total 9.5 m. Eave 6.1m/ridge 9.5m by photo proportion (two stories + attic); Overture ML 4.94m set aside as one-story.
- Materials: Cream stucco (ashlar texture at low contrast), dark asphalt roof, grey porch columns, dark glass.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003590.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003590.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003590

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "generally a two-story rectangular building with an early one-story rear addition"
> "steeply pitched intersecting gable roof of the main (west) portion"
> "A pyramidal roof on the west caps the attic story"
> "open porch spans the facade...features six Ionic columns"
> "glass-enclosed bay-vestibule with first-floor main entry centered on the facade"
> "two-story south facade has an exterior brick chimney"
> "saltbox style roof with the ridge running east-west"
> "original clapboard siding was covered in stucco"

## Improvements by stage

Stage 1 main + saltbox addition + intersecting/pyramidal roofs. Stage 2 six-column porch, glass vestibule, south bay, chimney, fenestration. Stage 3 foundation/cornice bands, shed dormers, second chimney.

## Gaps / labelled inference

- Intersecting-gable valleys simplified; pyramidal cap approximated as hip.
- Footprint jogs (garage-side) approximated; model rooted on west edge.
- Leaded-glass pattern not modeled (transom panel only).

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Rear addition reduced to the documented one-story saltbox (walls 3.0 m, slope to 4.05 m, rear windows/eave course) instead of the near-two-story blank block; centred glass bay-vestibule rebuilt as glazed front/cheeks with mullions, leaded transom band and cap, two-story bay window centred behind the Ionic porch, Ionic columns/capitals strengthened. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
