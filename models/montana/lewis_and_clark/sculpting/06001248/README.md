# Fisk, Robert and Elizabeth, House — NRHP 06001248 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `bb0ba44d-3e99-4917-aba3-054748655028`
- Anchor (sculpt origin): lon -112.03294478947369, lat 46.58741396842105 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 6.6 m, total 9.6 m. TEXT-ONLY (Photos PDF not digitized). Eave 6.6m/ridge 9.6m inferred from two stories + attic; Overture ML height 4.12m set aside.
- Materials: Cream clapboard (placeholder colour, text-only), dark imitation wood-shake roof/shingle band, stone foundation, dark glass.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001248.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001248.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001248

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "two-story building with a large attic making up an unfinished third level"
> "roofline is hipped toward the front, rear and sides. There are protruding gabled bays on the west, south and east sides"
> "siding separating the 1st and 2nd floor is decorative shingle siding"
> "front entry to the building faces west and includes a covered porch that is held up by four round columns"
> "North of the entry porch is a large bay window, 9' wide and 3' deep"
> "south side if the building is curved, resembling a turret bay"
> "rear elevation(east) of the building features, the two-story hipped kitchen wing"

## Improvements by stage

Stage 1 main hip-roof block + kitchen wing + turret bay + gabled bays. Stage 2 west/north porches with columns, 8ft door+sidelights, bay window, fenestration, chimneys. Stage 3 shingle band, foundation, balustrade rails, attic dormers.

## Gaps / labelled inference

- TEXT-ONLY: no photos; colours and exact window counts are labelled inference.
- Nine ridges/ten valleys simplified to main hip + gabled bays/dormers.
- Complex 18-pt footprint approximated inside its extent; porch/bay wall lines inferred.
