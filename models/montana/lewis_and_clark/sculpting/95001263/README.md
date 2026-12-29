# Childs Carriage House — NRHP 95001263 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `b51f0a49-6558-4dbf-9bbe-78dd14246cd1`
- Anchor (sculpt origin): lon -112.0339291125, lat 46.587280625 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 4.3 m, total 7.05 m. Eave 4.3m/ridge 7.05m: index total 7.05m (Overture height); 1.5-story stone barn proportions from nomination photos.
- Materials: Coursed native stone walls (stone texture), wood-shingle clipped-gable roof, dark glazed/wood openings, pale cut-stone quoins/trim.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001263.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001263.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001263

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "small, one-and-a-half story stone barn, built of coursed native stone"
> "rectangular mass with a clipped gable roof"
> "Heavy cut stone quoins finish the southeast corner"
> "Window and door openings feature segmental brick arches and heavy wooden sills"
> "primary facade faces south toward Sixth Avenue"
> "central opening spanned by a heavy wooden lintel marks the primary barn entrance, and a dormer is centered above the entrance"
> "On the east side, a doorway and window open on the first floor, a pair of windows are located in the gable"
> "On the west, three small windows illuminate the first floor, and a larger unit is centered beneath the gable on the second story"

## Improvements by stage

Stage 1 rectangular stone mass + jerkinhead roof. Stage 2 carriage entrance, centred gabled dormer, infilled east door, gable-end fenestration per text. Stage 3 SE quoins, eave course, heavy sills, chimney.

## Gaps / labelled inference

- Rear (NW) fenestration inferred — text/photos evidence in index covers S/E/W.
- Footprint polygon (7 pts, SW jog) approximated by 15.0x10.5m rectangle on the SE long edge; jog not massed.
- Chimney position inferred (not in index evidence).

## Round 5 improvement (sculptor, not judge — 2026-12-29)

South facade recomposed: carriage entrance enlarged and centred under the dormer with heavy lintel over the entrance only (full-width lintel band removed), carriage-door leaves, east infilled-door panel with window, west brick-arch window; dormer glazing/cap aligned on the entrance axis; clipped-gable ridge cap + sharpened clipped end edges/gable walls, stone plinth. Wall material now carries baseColorFactor (stone) with light pattern so identity reads in preview. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
