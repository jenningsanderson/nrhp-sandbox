# Crump--Howard House — NRHP 100000914 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `eb24164b-a8c8-4986-bd85-9788a297a4e4`
- Anchor (sculpt origin): lon -112.02362487142857, lat 46.588541414285714 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 4.5 m, total 7.5 m. TEXT-ONLY. Eave 4.5m/ridge 7.5m inferred (ML height 5.49m mean-like); colour inferred, text gives materials only.
- Materials: Cream board siding (inferred colour), patterned-shingle band/roof dark, stone foundation, dark glass.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000914.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000914.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000914

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "main house is a 1.5 story wood-frame north-south oriented Queen Anne building constructed on a stone foundation"
> "steeply-pitched hipped roof with lower cross gables (with a dominant, decorated front-facing gable)"
> "widow's walk is located on the northwest corner of the house, above the original front porch (now enclosed)"
> "single-story original front-porch component has a clipped northeast corner"
> "small fixed hexagonal window is located west of the entrance in the north wall"
> "one-story hipped-roof addition extends off the south side of the house"

## Improvements by stage

Stage 1 hip main + porch component + south addition + cross/front gables. Stage 2 hex window, paired windows, French doors, wall fenestration. Stage 3 foundation/shingle bands, pent roof, widow's-walk railing, stickwork, chimney.

## Gaps / labelled inference

- TEXT-ONLY: colours/proportions inferred from Section 7.
- Clipped NE porch corner approximated square; rear house/garage (2nd contributing) not in footprint, excluded.
- Spindlework/flared walls non-extant per text, omitted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Widow's walk built over the enclosed front porch (deck, full-perimeter posts/rails); decorated front gable with stickwork grid, medallion, pronounced pent-roof break and paired window breaking it; patterned-shingle band widened with course lines, stone foundation bands, chimney recoloured from dark blue to wall/trim. Text-only label remains. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
