# Montana Veterans and Pioneers Memorial Building — NRHP 04001357 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `cf64e3ac-61df-42cb-9741-3480563edaff`
- Anchor (sculpt origin): lon -112.01590336086956, lat 46.586402856521744 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 11.4 m, total 13.15 m. North wing 11.4m (3 stories + daylight basement, photo proportion); museum 6.4m; Overture 6.93m is museum/main-block only. Total 13.15m incl. penthouse (index).
- Materials: Indiana limestone ashlar, grey flat roofs/parapets, golden-bronze glass/bronze doors (accent), pale concrete canopy/trim.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001357.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001357.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001357

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "large, flat-roofed, L-shaped, asymmetrical building, reinforced concrete construction, finished with Indiana limestone"
> "north wing is three stories tall, with a daylight basement; south wing houses the museum area, single story with full basement"
> "1970 one-story addition fills space between original wings; 1986 addition extends east from north wing"
> "polished mahogany colored Minnesota Granite surrounds heavy bronze double doors; recessed curtain wall rises to full three-story height"
> "horizontal, windowless expanse of museum wing to south, vertical massive research facility to north"
> "flat concrete slab canopy with decorative bronze fascia projects above entry doors"

## Improvements by stage

Stage 1 zoned L massing (north/infill/museum/SW). Stage 2 west curtain-wall entrance, canopy on square pillars, ribbon windows, blank museum walls. Stage 3 penthouse/roof plant, plinth/cornice bands, loading recess, lettering panel.

## Gaps / labelled inference

- Zone split approximated from footprint steps + photos; 1986 addition not separately massed.
- Entrance lettering represented as panel only; ribbon mullion counts approximate.
- Canopy projects west beyond footprint (real feature).

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Entry elevation rebuilt: granite-surround frame, recessed three-story bronze/gold curtain wall with mullion grid + floor bands, bronze double doors, flat subdivided canopy with bronze fascia on thicker square pillars; regular ribbon-window bands with mullion piers on north wing (west+north); flat parapet roof panels/bands on north and museum wings. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
