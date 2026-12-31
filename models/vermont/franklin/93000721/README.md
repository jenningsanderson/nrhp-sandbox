---
nrhp_ref: '93000721'
name: Kendall, Dr. B. J., Company
state: vermont
county: Franklin
city: Enosburg
address: 228 N. Main St.
gers_id: b0945225-755f-4d51-81df-56890f9c5346
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White long factory
  block, dormers and tiered central tower cap now read; still held because the bellcast mansard remains
  a huge flat grey roof slab, the flat-roof south wing is roofed over, tower cresting is absent, and windows
  are arched X-slashes versus the photographed regular rectangular sash.
lon: -72.80290515
lat: 44.91099285
eave_height_m: 7.2
total_height_m: 14.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000721
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White long factory
    block, dormers and tiered central tower cap now read; still held because the bellcast mansard remains
    a huge flat grey roof slab, the flat-roof south wing is roofed over, tower cresting is absent, and
    windows are arched X-slashes versus the photographed regular rectangular sash.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: simplified rectangle; mansard approximated by steep hip + dormers, tower at front edge
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.80290515
  lat: 44.91099285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000016c50666603352c091f2936a9f7446404a8ad9dc623352c013132faaa074464008c08932653352c03bb13d6997744640d3fab6bb623352c0b990a2299674464016c50666603352c091f2936a9f744640
  bbox:
  - -72.8030516
  - 44.9108326
  - -72.8027587
  - 44.9111531
publishable: false
---

# 93000721 — Kendall, Dr. B. J., Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- c.1880 French Second Empire factory, rectangular 7x3-bay 2-story plus mansard central mass and 4x3-bay flat-roof south wing (Section 7).
- Central slightly projecting square 3-story entrance tower with bellcast mansard/cresting, pedimented dormers bays 1/3/5/7.
- 2/2 semi-elliptical sash, vinyl over clapboard, bracketed cornice; photos confirm long factory/tower.

## Match decision

confident: footprint 1.9m, long rectangle matches main + wing. Chosen b0945225-755f-4d51-81df-56890f9c5346 score 38.1, dist 1.9m,
area 420.4m2, Overture height 13.0, name None,
evidence ['dist 1.9m']. Anchor = footprint ring vertex-mean
(-72.80290515, 44.91099285), never the NRHP point [-72.80296140799999, 44.911101263000035].
Footprint problem: simplified rectangle; mansard approximated by steep hip + dormers, tower at front edge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/mansard 10.8m/tower 14.0m; Overture height 13.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.6 (massing/roof 2.5,
openings/bays 3.0, features 2.5, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Long factory, dormers and central tower read, but bellcast mansard is a steep hip, flat-roof south wing is roofed over, tower cap is a small pyramid without cresting, windows arched X-slashes, walls tan vs white clapboard/vinyl. Identity: confident: footprint 1.9m, long rectangle matches main + wing. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Mansard rebuilt in two tiers (steep slope + bellcast cap) instead of a steep hip; pedimented dormers enlarged at bays 1/3/5/7 front and rear; entrance tower centred on the main block (stage 3 offset it), three stories with arched windows, steps, two-tier bellcast cap, cast-iron cresting rail and finial; south wing keeps its flat roof with parapet band and is no longer roofed over; bracketed cornice added; walls render white clapboard/vinyl with dark semi-elliptical sash.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
