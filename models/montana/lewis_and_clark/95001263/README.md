---
nrhp_ref: '95001263'
name: Childs Carriage House
state: montana
county: Lewis and Clark
city: Helena
address: 318 E. Sixth Ave.
gers_id: b51f0a49-6558-4dbf-9bbe-78dd14246cd1
status: finished
publishable: true
held_reason: null
lon: -112.0339291125
lat: 46.587280625
eave_height_m: 5.57
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001263
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0339291125
  lat: 46.587280625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000080000008533ae6e2b025cc09d4a06802a4b47402c1f93d629025cc006c13e952e4b47406ca928032c025cc02935c52d304b4740e94e0bb92d025cc043e55fcb2b4b4740fb04508c2c025cc0916e3ab82a4b47409ca0f2542c025cc06d7eb2182b4b47409cffb2d62b025cc0916e3ab82a4b47408533ae6e2b025cc09d4a06802a4b4740
  bbox:
  - -112.0340407
  - 46.5872345
  - -112.0338036
  - 46.5874078
  index_anchor_offset_m: 4.0
---

# Childs Carriage House — NRHP 95001263 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `b51f0a49-6558-4dbf-9bbe-78dd14246cd1`
- Anchor (sculpt origin): lon -112.0339291125, lat 46.587280625 — verified
  footprint-ring vertex mean from `county index.yaml anchor`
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

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Held fix (re-judge: roof reads broad hip, stone flat tan): all large planes panelized (<=1.6 m panels; kills diagonal-wedge mis-sort that hid the east window, panels read as coursing), coursed-stone horizontal courses on all faces, cut-stone quoins at all four corners, segmental brick arches (brown arch ring + dark sash) on south/east/west openings, carriage-door planks + diagonal braces, wood-shingle courses on both slopes, bold clipped-gable hip rafters, dormer cheeks/window enlarged. `candidate.gltf` is now stage 6 (3,342 tris; bounds x -7.3..9.8, h -0.1..7.6, z -13.8..5.2); `iteration-6.png` rendered via `pipeline/render_gltf_png.py`.

## Judge reviews

# 95001263 Childs Carriage House — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (16.6x18.3m bbox, h7.6m; 544 tris), sculptor iteration-3.png, judge-rendered iteration-4-judge.png (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.0 | 3.0 | 3.0 | 3.20 | **FAIL** |

Rectangular 1.5-story mass, clipped-gable intent, central dormer, segmental-arch openings and SE quoins are present. Against the nomination photo the south composition is off: carriage opening is not centred under the dormer and the flanking window rhythm does not match (photo: central entrance, window to its east). Roof reads as a broad hip rather than a clipped gable; coursed native stone is a flat tan with no stone/brick-arch material separation.

**Largest fix:** Recompose the south facade: centre the carriage entrance under the dormer, place the east window/infilled door per text+photo, and sharpen the clipped-gable roof ends.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.5 / 3.5 / 3.0 / 3.5 (mean 3.40)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Carriage entrance centred under dormer with arched openings; roof still reads broad hip over clipped gable and stone material flat tan.
- Verdict: **HELD**

## REJUDGE — round 6 (independent judge round6, 2026-12-29)

- Re-judge agent: independent judge round6 (session unknown; did not sculpt this building)
- Viewed: `iteration-6.png` + README evidence/round-6 fix + prior JUDGE verdicts + candidate.gltf bounds/materials. No sculpt/index edits.
- Scores (massing / openings / features / materials / footprintFit, /5): 4.0 / 4.0 / 3.5 / 3.5 / 3.5 (mean 3.70)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Largest discrepancy: Roof still reads somewhat broad/hip-like and wood-shingle courses render as pale dashes; dormer is small. Coursed stone, quoins, segmental-arch openings, centred braced carriage doors under the dormer, and clipped-gable massing are now legible.
- Verdict: **PASS**
