---
nrhp_ref: '89000433'
name: Boright, Sheldon, House
state: vermont
county: Franklin
city: Richford
address: 122 River St.
gers_id: 128ace9f-c691-4a08-9f91-a66110635e0e
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Central tower, projecting
  gables and wrap porch/porte-cochere now read in white clapboard, fixing the stage-3 pyramid-lump/slab
  defects; still held because roof planes are chaotic overlapping slabs, brackets/stained sash do not
  read, windows are sparse blue X-slashes, and the massive brick chimney is not legible.
lon: -72.67512092222222
lat: 44.99838602222222
eave_height_m: 7.2
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000433
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Central tower,
    projecting gables and wrap porch/porte-cochere now read in white clapboard, fixing the stage-3 pyramid-lump/slab
    defects; still held because roof planes are chaotic overlapping slabs, brackets/stained sash do not
    read, windows are sparse blue X-slashes, and the massive brick chimney is not legible.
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
footprint_problem: complex irregular footprint merges main/ell/porch; tower/gables simplified
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.67512092222222
  lat: 44.99838602222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000747ee59c332b52c0f6bb0befcd7f4640fd8c66c0342b52c0682101a3cb7f46403210ba3a362b52c0b5e62219cd7f46403d00f3da362b52c0dfc72cd6cb7f4640f6251b0f362b52c0c26c020ccb7f464026620097362b52c010f6dcf8c97f46400e7ff21c362b52c0dbfcbfeac87f464015731074342b52c0940e7b46c77f4640cf705ef7312b52c06e0c4b4dcc7f4640747ee59c332b52c0f6bb0befcd7f4640
  bbox:
  - -72.6752231
  - 44.9982689
  - -72.6749247
  - 44.9984721
publishable: false
---

# 89000433 — Boright, Sheldon, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- Queen Anne house, 2.5-story clapboard balloon frame, asymmetrical plan, three projecting gables and central two-stage tower (Section 7).
- Grey slate roof with red floral band/cresting, massive exterior brick chimney east, grooved gable boarding/brackets.
- Wrap porch/porte-cochere, varied stained-glass sash, rear service ell/garage; photos confirm tower/gables/porch.

## Match decision

reassigned from full Overture extract at corrected location; NRHP point far NW. Chosen 128ace9f-c691-4a08-9f91-a66110635e0e score 0, dist Nonem,
area 268.0m2, Overture height 6.209635257720947, name None,
evidence ['reassigned from full Overture extract (see identity)']. Anchor = footprint ring vertex-mean
(-72.67512092222222, 44.99838602222222), never the NRHP point [-72.67851344899998, 45.00027852900007].
Footprint problem: complex irregular footprint merges main/ell/porch; tower/gables simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 11.0m/tower 14.2m; Overture height 6.2m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.2 (massing/roof 2.5,
openings/bays 2.0, features 2.0, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Central tower and gables read only as pyramid/hip lumps; wrap porch/porte-cochere is a slab on stilts, projecting gables/brackets/stained sash absent, windows red blocks, walls tan vs clapboard, massive brick chimney reads as red roof patch. Identity: reassigned from full Overture extract at corrected location; NRHP point far NW. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Central tower rebuilt in two stages with arched tower windows, pyramidal slate cap and cresting finial; two projecting gable bays with brackets and stained sash added to the front (three projecting gables with the tower bay); wrap porch rebuilt with deck, seven columns, shed roof and balustrade plus a porte-cochere extension on the east; the massive exterior chimney is a tapered, capped dark-masonry stack instead of a red accent block, and windows are dark stained glazing instead of red blocks; walls render clapboard.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
