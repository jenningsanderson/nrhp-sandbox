# Summit Lodge — NRHP 90000723 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `bdf61312-c44d-4ecf-9fe2-ca45840e00e6`
- Anchor (sculpt origin): lon -112.45376759999999, lat 46.7972474 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 4.21 m, total 5.76 m. Eave 4.21m/ridge 5.76m from index (Overture height); 60x25ft cabin per nomination.
- Materials: Brown board-and-batten (clapboard texture), rolled green asphalt roof, log posts/railings, pale stone chimney.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000723.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000723.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000723

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "wood frame construction with exterior board and batten siding"
> "measures 60' by 25' overall, with a 5' wide jog at the north end"
> "roof is covered with rolled green asphalt"
> "full width front porch that extends the length of the east elevation"
> "log supports and decorative unpeeled log railings"
> "massive stone chimney rises from the ground level underneath the porch and pierces the porch roof at the northern end"
> "large plate glass window at the north end"

## Improvements by stage

Stage 1 cabin+jog+porch roof massing. Stage 2 log posts/railings, sash + plate glass, stone chimney. Stage 3 log 'M', pier foundation, eave board.

## Gaps / labelled inference

- West/rear fenestration inferred.
- Slope/retaining wall not modeled (flat datum).
- Dining hall/generator/woodshed are separate buildings, excluded.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

East porch rebuilt as attached full-length porch: deck, own subdivided shed roof with fascia beam, thicker log supports, unpeeled-log top/bottom rails + balusters with enlarged central log 'M' on a contrast panel, massive stone chimney (coursed, capped) rising through the porch roof at the north end; board-and-batten strips + 6-light sash rhythm on the east wall, foundation band. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
