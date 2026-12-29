# Wassweiler Hotel and Bath Houses — NRHP 78001688 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `d481ed87-bdd0-4141-a96f-bf9ebb712785`
- Anchor (sculpt origin): lon -112.10602388888888, lat 46.597463777777776 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 3.4 m, total 6.75 m. Eave 3.4m/ridge 6.75m from index; one-story brick hotel proportions from 1978 photos.
- Materials: Red brick walls, dark shingle roofs, pale fieldstone foundation/porch, dark glass.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001688.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001688.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001688

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "ONE-story red brick hotel on fieldstone foundation, steep gable roof"
> "L-shaped older part + lower gabled east/rear addition + shed-roof west addition"
> "wood porch across front (south), segmental-arched 2/2 & 6/6 double-hung windows with carved wood caps"
> "FOUR brick chimneys, north addition doors (porch gone), no north windows except basement door"

## Improvements by stage

Stage 1 main steep gable + east wing + west shed. Stage 2 south porch/posts, arched windows, four chimneys, north door. Stage 3 foundation band, porch rail, carved caps.

## Gaps / labelled inference

- Separate rubble-stone bathhouse (2nd contributing building) excluded — not in matched footprint.
- East/west addition roof steps approximated; porch modelled across SE front only per 1978 photo.
- Colours estimated (B/W photos; text says red brick).

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Material identity fixed: wall material now carries red-brick baseColorFactor with light brick pattern (was rendering plain tan), native fieldstone foundation band + course line + brick water table on all three parts, four brick chimneys rebuilt in wall (red brick) material with trim caps, segmental-arch windows and brick belt courses re-read on the south front. Separate bathhouse still excluded (not in footprint). `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
