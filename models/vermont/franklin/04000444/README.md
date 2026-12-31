---
nrhp_ref: '04000444'
name: Sweat--Comings Company House
state: vermont
county: Franklin
city: Richford
address: 10-12 Powell St.
gers_id: 83bedb86-3e83-49f0-a8ba-5dcbf60ef53f
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix lands: windowed
  broad front wall dormer, full-width hip porch on half-height piers with deck and rails, white clapboard.
  Remaining: twin centre entries unreadable behind porch, chimney cream and perched at ridge, chosen footprint
  excludes porch depth. No regression.'
lon: -72.6736091
lat: 44.9962218
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000444
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix lands: windowed
    broad front wall dormer, full-width hip porch on half-height piers with deck and rails, white clapboard.
    Remaining: twin centre entries unreadable behind porch, chimney cream and perched at ridge, chosen
    footprint excludes porch depth. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 2.5
footprint_problem: duplicate/overlapping footprints; chosen footprint excludes porch depth
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.6736091
  lat: 44.9962218
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a5b448241b2b52c0c2d20a1d857f464015223bca1c2b52c0bb0f9b23867f464038b066ae1d2b52c02ebd4747837f4640c84274081c2b52c03480b740827f4640a5b448241b2b52c0c2d20a1d857f4640
  bbox:
  - -72.6736866
  - 44.9961625
  - -72.6735316
  - 44.9962811
publishable: false
---

# 04000444 — Sweat--Comings Company House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.50); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1909 two-story 3x3-bay Colonial Revival duplex, nearly square wood frame, truncated hip roof, clapboard (Section 7).
- Twin centre front entries, broad front wall dormer, full-width hip porch on half-height columns.
- Symmetrical three-bay elevations; photo confirms square duplex, porch, dormer and hip roof.

## Match decision

reassigned within candidates: 83bedb86 square 10.6x8.6m chosen; point-in 2be75a0f fragment rejected as too small. Chosen 83bedb86-3e83-49f0-a8ba-5dcbf60ef53f score 38.5, dist 1.5m,
area 91.9m2, Overture height 6.0, name None,
evidence ['dist 1.5m']. Anchor = footprint ring vertex-mean
(-72.6736091, 44.9962218), never the NRHP point [-72.67369088199996, 44.996219531000065].
Footprint problem: duplicate/overlapping footprints; chosen footprint excludes porch depth.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/ridge 8.6m; Overture height 6.0m matches eave.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Broad front wall dormer is a blank slab with no windows, full-width hip porch is a flat slab on tall thin columns with no deck/rails/half-height piers, twin centre entries are unreadable, and clapboard renders beige; chosen footprint excludes porch depth.

Fix applied: windowed broad front wall dormer, full-width hip porch on half-height piers with deck and rails, twin centre entries, white clapboard. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
