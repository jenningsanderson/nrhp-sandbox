---
nrhp_ref: '88002175'
name: Richwood Estate
state: vermont
county: Franklin
city: St. Albans
address: N of St. Albans off US 7
gers_id: 7a7c566b-2cb5-4139-9fa7-81cca4642e25
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Purple slate, quoins,
  dormers and a porte-cochere canopy are present, but the mansard still reads as a huge plain purple hip
  slab swallowing the stone house; walls read brown brick rather than redstone/limestone, dormers are
  tiny, entrance/south pavilions do not read, and carriage barn remains absent, so still held.
lon: -73.09634787058823
lat: 44.863271747058825
eave_height_m: 6.4
total_height_m: 12.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002175
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Purple slate,
    quoins, dormers and a porte-cochere canopy are present, but the mansard still reads as a huge plain
    purple hip slab swallowing the stone house; walls read brown brick rather than redstone/limestone,
    dormers are tiny, entrance/south pavilions do not read, and carriage barn remains absent, so still
    held.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 2.5
footprint_problem: merged house/pavilions/kitchen wing; carriage barn not in footprint/not modelled, mansard
  approximated by steep hip + dormers
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.09634787058823
  lat: 44.863271747058825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000200000012000000c6f7c5a52a4652c0848bcba77d6e464003d19332294652c096f6bcd17d6e46400904954c294652c042debc827e6e46404af6bea7284652c0d198a48d7e6e4640a4271bc5284652c0ab26e373826e46402720dc53284652c07ca2467c826e4640c817a364284652c0cec87b30846e4640916e3ab82a4652c0bc5d8a06846e4640c0f2d6af2a4652c034c2363d836e464013190c642c4652c0f3d2a81b836e4640b4e2c0502c4652c0294effa3806e46405ac86d452c4652c0838593347f6e4640e96b4c3e2c4652c01f36ec527e6e46408a1ef8182c4652c048b599547e6e4640c66757c62b4652c097ba75487b6e4640babc395c2b4652c0c139234a7b6e46409d33fd6d2a4652c0d3d226987b6e4640c6f7c5a52a4652c0848bcba77d6e464004000000eafe56572a4652c0e9ac60657e6e4640c0aa1f402b4652c02b6edc627e6e4640eafe56572a4652c0a2e6f5717e6e4640eafe56572a4652c0e9ac60657e6e4640
  bbox:
  - -73.0964594
  - 44.8631373
  - -73.0962114
  - 44.8634091
publishable: false
---

# 88002175 — Richwood Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1871 French Second Empire house, two stories, Isle La Motte redstone foundation/first floor, limestone quoins/surrounds, purple slate mansard/hip roof (Section 7).
- Central 3x3-bay block, two-story entrance pavilion, shed dormers, fishscale/diamond slate, brick chimneys.
- Porte-cochere SW, south pavilion, NE kitchen wing; carriage barn separate NE. Photos confirm stone/mansard house.

## Match decision

confident: footprint 3.0m, complex house plan. Chosen 7a7c566b-2cb5-4139-9fa7-81cca4642e25 score 37.0, dist 3.0m,
area 403.6m2, Overture height 11.2, name None,
evidence ['dist 3.0m']. Anchor = footprint ring vertex-mean
(-73.09634787058823, 44.863271747058825), never the NRHP point [-73.09627572599999, 44.86343402600005].
Footprint problem: merged house/pavilions/kitchen wing; carriage barn not in footprint/not modelled, mansard approximated by steep hip + dormers.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 10.6m; Overture height 11.2m agrees.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.3 (massing/roof 2.5,
openings/bays 2.0, features 2.0, materials/color
2.5, footprint fit 2.5). Largest discrepancy:
Purple slate colour noted, but mansard is a steep plain hip swallowing the 3x3-bay stone house; shed dormers tiny/at rear, entrance/south pavilions and porte-cochere do not read, windows sparse, walls tan vs redstone/limestone, carriage barn absent. Identity: confident: footprint 3.0m, complex house plan. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Roof rebuilt as the documented flared purple-slate mansard with the prominent hip roof above it (stage 3 was a plain steep hip swallowing the house), on both the central block and south pavilion/wing; entrance pavilion centred on the facade (stage 3 offset it from the door) with double doors, arched window and steps; shed dormers enlarged on pavilion face and outer bays front and rear; porte-cochere with columns and fascia on the south wing; limestone quoins and band against redstone walls, which now render redstone instead of tan. The carriage barn is a separate building outside this footprint and remains unmodelled, as recorded.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
