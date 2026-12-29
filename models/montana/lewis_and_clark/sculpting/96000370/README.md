# Stedman Foundry and Machine Company — NRHP 96000370 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `d0c074b4-41f7-437e-a5ed-36a3afe3ef90`
- Anchor (sculpt origin): lon -112.0761182142857, lat 46.60879714285714 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 5.2 m, total 7.0 m. Central eave 5.2m/ridge 7.0m, shed eave 3.4m by photo proportion; Overture ML 6.18m is not a ridge measurement.
- Materials: Rough limestone walls (stone texture), corrugated steel roofs, dark divided-light openings, pale cornice trim.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000370.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000370.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000370

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "three large stone buildings"
> "thick random pattern, rough quarried limestone bearing walls"
> "Tall story center gable masses with full-length, lower shed appendages"
> "series of 11 large openings alternating with stone piers"
> "primary entrance covered by a projecting gable, supported on knee braces"
> "clerestory above the shed roof is boarded over"
> "anchored with decorative, starshaped fittings"
> "pattern house is three stories high"

## Improvements by stage

Stage 1 two gabled mill masses + shed appendages + link. Stage 2 11 south openings, clerestories, loading doors, entrance gable/knee braces, chimney remnant. Stage 3 star tie-rod discs, cornice bands.

## Gaps / labelled inference

- FOOTPRINT MISMATCH: 3-story pattern house outside 42x19m polygon, not modeled; which two buildings the polygon covers is inference.
- Heights by photo proportion; entrance gable depth approximate.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Primary elevation restored: 11 large openings with alternating stone piers and star tie-rod anchors on the machine-shop south face, boarded clerestory band with mullions above the shed roof, enlarged knee-braced projecting gable entrance with double doors and posts, shed eave course and recessed concrete link for three-building separation (pattern house still outside footprint, flagged). Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
