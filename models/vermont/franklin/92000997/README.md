---
nrhp_ref: '92000997'
name: Montgomery House
state: vermont
county: Franklin
city: Montgomery
address: VT 118
gers_id: ef34c99c-67f1-4884-9dfe-26d26984bbd3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Twin white gable
  fronts, two-story porch with balustrade, regular windows, brick main block and cream wood wing now read,
  fixing the stage-3 single-mass collapse; still held because footprint captures main/brick wing only
  (barn/garage ells absent), twin doors/Tuscan columns are thin, and side elevations are sparse.
lon: -72.6400685875
lat: 44.901398125
eave_height_m: 7.0
total_height_m: 11.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000997
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Twin white gable
    fronts, two-story porch with balustrade, regular windows, brick main block and cream wood wing now
    read, fixing the stage-3 single-mass collapse; still held because footprint captures main/brick wing
    only (barn/garage ells absent), twin doors/Tuscan columns are thin, and side elevations are sparse.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: merged main/brick wing only; wood wing/barn/garage ells not captured, twin gables modelled
  over main block
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.6400685875
  lat: 44.901398125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006b7f677bf42852c0874f3a9160734640ce667a2ef82852c01382b0ae657346408627aa6df92852c02669a3df6373464064cdc820f72852c0347ff1b1607346406457ff8cf72852c07b8d131560734640c950ba99f62852c05875b1c45e734640f9331713f62852c0cfd325885f734640884dbf9ff52852c058a3c3e85e7346406b7f677bf42852c0874f3a9160734640
  bbox:
  - -72.6402239
  - 44.9013296
  - -72.639922
  - 44.9015406
publishable: false
---

# 92000997 — Montgomery House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- c.1803 Federal hotel, 2.5-story brick twin-gable-front main block 6x2 bays, original 2-story brick rear wing 3x4 bays (Section 7).
- Common-bond brick, sheet-metal twin gables joined by cross gable, brick pilasters/denticulated cornice, 6/6 sash/shutters.
- Twin front doors/balcony doors, 1987 one-story porch with Tuscan columns/balustrade; wood wing/barn ell beyond. Photos confirm.

## Match decision

defensible weak match: nearest footprint 10.0m; named St Bartholomew footprint rejected. Chosen ef34c99c-67f1-4884-9dfe-26d26984bbd3 score 30.0, dist 10.0m,
area 230.0m2, Overture height 8.9, name None,
evidence ['dist 10.0m']. Anchor = footprint ring vertex-mean
(-72.6400685875, 44.901398125), never the NRHP point [-72.64030672199993, 44.901554186000055].
Footprint problem: merged main/brick wing only; wood wing/barn/garage ells not captured, twin gables modelled over main block.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.4m; Overture height 8.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.2 (massing/roof 2.0,
openings/bays 3.0, features 1.5, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Twin-gable-front brick hotel collapses to a single hip/gable mass; two-story porch with Tuscan columns/balustrade and twin doors absent, regular X windows only, walls tan vs brick with white gables, wood wing/barn ells not captured. Identity: defensible weak match: nearest footprint 10.0m; named St Bartholomew footprint rejected. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Twin-gable front rebuilt as two parallel gable roofs with white gable triangles and a valley between (stage 3 overlapped three gables into one hip/gable mass); twin front doors with balcony doors above, brick pilasters and denticulated cornice on the front; two-story porch with decks, Tuscan columns on both levels and balustrades; shuttered 6/6 sash on the sides; the wood wing/barn ell is modelled in pale clapboard beyond the brick wing; walls render brick with dark glazing.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
