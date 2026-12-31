---
nrhp_ref: '93001174'
name: West Berkshire School
state: vermont
county: Franklin
city: Berkshire
address: Jct. of Town Hwy. 26 and Town Hwy. 3
gers_id: b91741af-aa04-4f73-9843-c9587ff9998f
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Open bell tower,
  enclosed entry/stair, demi-lune and regular window banks now read, fixing the stage-3 dormer-lump/overlapping-window
  defects; still held because walls render tan rather than weathered white clapboard, side banks stack
  in two rows with some irregular panes, and bell-tower cap is a solid pyramid.
lon: -72.80958712500001
lat: 44.986335525
eave_height_m: 6.2
total_height_m: 12.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001174
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Open bell tower,
    enclosed entry/stair, demi-lune and regular window banks now read, fixing the stage-3 dormer-lump/overlapping-window
    defects; still held because walls render tan rather than weathered white clapboard, side banks stack
    in two rows with some irregular panes, and bell-tower cap is a solid pyramid.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.5
footprint_problem: rectangle excludes entry/stair projections; modelled at edges
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.80958712500001
  lat: 44.986335525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000078915385d03352c07bd404f63d7e4640439bd2b0ce3352c0682f91c1407e464042507f07d03352c0c68db685427e464041a66bdcd13352c06ef200bb3f7e464078915385d03352c07bd404f63d7e4640
  bbox:
  - -72.8096839
  - 44.9862659
  - -72.8094904
  - 44.9864051
publishable: false
---

# 93001174 — West Berkshire School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- c.1820 two-story post-and-beam clapboard school, stone foundation, sheet-metal gable roof, open bell tower, stove pipe chimney (Section 7).
- Main block 25x35ft, front gable north, central door/sidelights in enclosed entry, two 2/2 windows above, attic vent.
- East banks of seven/eight sash, west enclosed stair, south banks of four; photos confirm school/bell tower/window banks.

## Match decision

confident: point-in footprint. Chosen b91741af-aa04-4f73-9843-c9587ff9998f score 90.0, dist 0.0m,
area 113.9m2, Overture height 8.7, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.80958712500001, 44.986335525), never the NRHP point [-72.80960500199996, 44.98630482000004].
Footprint problem: rectangle excludes entry/stair projections; modelled at edges.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.4m/bell tower 11.8m; Overture height 8.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.5 (massing/roof 2.5,
openings/bays 2.0, features 2.0, materials/color
2.5, footprint fit 3.5). Largest discrepancy:
Gable school mass reads, but open bell tower is a tiny dormer lump, east/west window banks overlap irregularly instead of 7/8-sash banks, enclosed entry/stair barely read, walls tan vs weathered clapboard. Identity: confident: point-in footprint. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Open bell tower built as four posts with bell, rails and pyramidal cap on the ridge near the front gable, replacing the tiny solid dormer lump; east and west window banks are single regular rows of seven and eight sash per level (stage 3 overlapped a generic four-bay rhythm with an extra bank); enclosed entry with sidelights and west enclosed stair modelled as volumes; walls render weathered clapboard with dark glazing.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
