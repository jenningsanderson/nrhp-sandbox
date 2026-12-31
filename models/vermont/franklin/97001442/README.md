---
nrhp_ref: '97001442'
name: Kemp--Shepard House
state: vermont
county: Franklin
city: Georgia
address: VT 104A, 1 mi. SE of US 7
gers_id: d9768479-3e7b-42c6-9f3e-7bcd4ff80948
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Red-brick main/ell
  distinguished from cream clapboard rear wing, ell porch and seated chimneys fix the stage-3 uniform-tan/floating-chimney
  defects; still held because sidehall entry, diamond light and black-glazed cornice do not read, windows
  are sparse X-slashes, and roof planes merge the three gabled masses.
lon: -73.09168155833333
lat: 44.683324391666666
eave_height_m: 5.2
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001442.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001442.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001442
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Red-brick main/ell
    distinguished from cream clapboard rear wing, ell porch and seated chimneys fix the stage-3 uniform-tan/floating-chimney
    defects; still held because sidehall entry, diamond light and black-glazed cornice do not read, windows
    are sparse X-slashes, and roof planes merge the three gabled masses.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: merged house/ell/wing footprint; three masses modelled, colours of wing simplified
  to brick palette
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.09168155833333
  lat: 44.683324391666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000077949405dd4552c02d38cd4c7a574640a629029cde4552c0af44fbb37a574640d5f2b9c9de4552c033fb3c46795746404c231c69df4552c051700c5c795746409f4f8990df4552c0f29b1d04785746404694f606df4552c0da2b3de4775746401d9f7f71df4552c0837c1a4174574640fafce6b4dd4552c00070ecd973574640b2086a9ddd4552c071c971a7745746401ed9017cdc4552c083aa2c6574574640b958ac3cdc4552c0a6d6fb8d765746409b81806bdd4552c07cb372d47657464077949405dd4552c02d38cd4c7a574640
  bbox:
  - -73.0917703
  - 44.683223
  - -73.0915672
  - 44.6834321
publishable: false
---

# 97001442 — Kemp--Shepard House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- c.1830 Greek Revival brick sidehall farmhouse, 1.5-story 3x3-bay main block, 3x1-bay east ell and older clapboard rear wing (Section 7).
- Red brick veneer, black glazed brick cornice/diamond, standing-seam roofs, central chimneys each section.
- Sidehall entry with sidelights/pilasters, 12/12 and 8/8 windows, ell porch; photos confirm brick house/ell/porch.

## Match decision

reassigned from full Overture extract at corrected coordinates; NRHP point displaced. Chosen d9768479-3e7b-42c6-9f3e-7bcd4ff80948 score 0.0, dist 189.9m,
area 237.2m2, Overture height 3.1755049228668213, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.09168155833333, 44.683324391666666), never the NRHP point [-73.08952641179268, 44.68236315951132].
Footprint problem: merged house/ell/wing footprint; three masses modelled, colours of wing simplified to brick palette.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.2m/ridge 8.2m; Overture height 3.2m is ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.3 (massing/roof 3.0,
openings/bays 2.0, features 2.0, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Three gabled masses and ell porch slab read, but sidehall entry/diamond/black-glazed cornice absent, one chimney floats, windows sparse black slashes, walls uniformly tan vs red brick main/ell and clapboard rear wing. Identity: reassigned from full Overture extract at corrected coordinates; NRHP point displaced. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Sidehall entry built with sidelights, pilasters, entablature and steps at the side bay; black-glazed brick cornice band and gable diamond added; rear wing now pale clapboard against the red-brick main block and ell (stage 3 was uniformly tan/brick); ell porch has deck, columns, balustrade and hip roof; the floating ell chimney is seated on its ridge and all chimneys are masonry; walls render red brick with dark glazing.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
