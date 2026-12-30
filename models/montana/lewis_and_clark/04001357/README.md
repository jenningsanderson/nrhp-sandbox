---
nrhp_ref: '04001357'
name: Montana Veterans and Pioneers Memorial Building
state: montana
county: Lewis and Clark
city: Helena
address: 225 North Roberts
gers_id: cf64e3ac-61df-42cb-9741-3480563edaff
status: finished
publishable: true
held_reason: null
lon: -112.01590336086956
lat: 46.586402856521744
eave_height_m: 6.93
total_height_m: 13.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001357
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# Montana Veterans and Pioneers Memorial Building — NRHP 04001357 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
iterations 1/2/3 are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `cf64e3ac-61df-42cb-9741-3480563edaff`
- Anchor (sculpt origin): lon -112.01590336086956, lat 46.586402856521744 — verified
  footprint-ring vertex mean from `models/montana/lewis_and_clark/footprints.json`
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

Entry elevation rebuilt: granite-surround frame, recessed three-story bronze/gold curtain wall with mullion grid + floor bands, bronze double doors, flat subdivided canopy with bronze fascia on thicker square pillars; regular ribbon-window bands with mullion piers on north wing (west+north); flat parapet roof panels/bands on north and museum wings. Wall baseColorFactor added. `candidate.gltf` is now stage 5; iteration 5 rendered.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Held fix (re-judge: bronze curtain entry faces away, ribbon windows tiny dots, roof wedge diagonals): all large planes panelized (<=2.6 m; flat roofs/walls no longer wedge), full three-floor ribbon-window bands with mullion piers on the visible east face, limestone panel joints + bronze slit windows + bronze door on the windowless museum south, museum-east joints/loading/slits, flat-roof panel seams + parapets on museum/infill/SW zones, penthouse ribbon windows, roof-plant louvres, granite entry frame + thicker canopy pillars + bronze fascia + entry steps, dark granite plinth. `candidate.gltf` is now stage 6 (8,024 tris; bounds x -27.4..32.4, h 0.0..13.2, z -27.4..38.4); iteration 6 rendered.

## Judge reviews

# 04001357 Montana Veterans and Pioneers Memorial Building — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (57.4x65.4m rotated bbox, h13.1m; 406 tris), sculptor iteration 3, judge-rendered iteration 4 (judge) (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.0 | 2.5 | 3.0 | 3.10 | **FAIL** |

L-plan, tall north wing vs low windowless museum wing, and flat-roof intent read. Fenestration does not: ribbon windows render as brown slashes, the full-height recessed bronze/gold curtain wall and bronze double doors are not legible, and the flat canopy on square pillars is fragmentary. Roof planes slope as wedges with pyramid skylight-like solids rather than flat slabs.

**Largest fix:** Rebuild the entry elevation: recessed three-story bronze/gold curtain wall, granite-surrounded bronze doors, flat canopy on square pillars, and regular ribbon-window bands on the north wing.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: iteration 5 + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 2.5 / 3.0 / 3.5 / 3.5 (mean 3.20)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: L-plan/flat roofs read, but bronze curtain-wall entry faces away/unverified and ribbon windows render as tiny dots; roof wedge diagonals persist.
- Verdict: **HELD**

## REJUDGE — round 6 (independent judge round6, 2026-12-29)

- Re-judge agent: independent judge round6 (session unknown; did not sculpt this building)
- Viewed: iteration 6 + README evidence/round-6 fix + prior JUDGE verdicts + candidate.gltf bounds/materials. No sculpt/index edits.
- Scores (massing / openings / features / materials / footprintFit, /5): 4.0 / 3.5 / 3.5 / 3.5 / 3.5 (mean 3.60)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Largest discrepancy: Bronze curtain-wall entry/canopy still faces away (only a fragment at left) and the long north-wing face toward camera is mostly blank limestone paneling; L-plan tall-north/low windowless museum massing, flat panelled roofs, east three-floor bronze ribbon bands, museum bronze door/slits and penthouse now read clearly.
- Verdict: **PASS**
