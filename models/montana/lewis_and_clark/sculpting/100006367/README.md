# F.M. Mack General Store — NRHP 100006367 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `d8fb204a-ac16-43aa-a02f-2e78441ed19c`
- Anchor (sculpt origin): lon -112.39260122222223, lat 47.49233246666667 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 5.36 m, total 6.4 m. Parapet 6.4m by photo proportion; Overture 5.36m treated as side eave, manifest total 8.56m rejected.
- Materials: White clapboard, grey shed roofs, dark storefront glass, pale sign band/cornice/bulkheads.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006367.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006367.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006367

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "a frame building with paired bracketed cornice"
> "white clapboard false-front store, tall sign band, upper clerestory band of small panes"
> "ground storefront 4+4 large panes flanking recessed central double door with sidelight/transom, panelled bulkheads"
> "side walls stepping/sloping down to a lower rear (NW) wing with shed roof, brick chimney on rear wing"

## Improvements by stage

Stage 1 false-front block, stepped sides, rear wing. Stage 2 sign band, clerestory, storefront, bulkheads, side openings, chimney. Stage 3 cornice cap, paired brackets, blade sign.

## Gaps / labelled inference

- NPS Text/Photos PDFs not digitized — sculpted from Historic Montana text + photographs, labelled.
- Sign lettering not modeled (blank band/blade). Rear wing form from historic photo only.
- Merged-blob footprint: main block rooted on SE front edge, blob corners left empty.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

SKIPPED (footprint-held, document only): footprintFit 2.5, merged-blob footprint, parapet/false-front + bracketed cornice unresolved within the blob. No sculpt.py/candidate/render change in round 5; needs footprint separation/rematch decision before any further sculpting.
