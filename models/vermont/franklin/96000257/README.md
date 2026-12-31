---
nrhp_ref: '96000257'
name: St. Albans Town Hall
state: vermont
county: Franklin
city: St. Albans
address: VT 36 (Lake Rd.)
gers_id: a6d01b8c-0b90-49af-bebd-6b396905f85f
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick L-plan main
  block and hip wing, chimneys and regular arched windows now read; still held because the engaged tower
  and tall round-arch tripartite window do not read as the photographed gabled front, round-arch entries
  are distorted slashes, and roofs are flat hip slabs.
lon: -73.138412475
lat: 44.80854301875
eave_height_m: 7.0
total_height_m: 11.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000257
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick L-plan main
    block and hip wing, chimneys and regular arched windows now read; still held because the engaged tower
    and tall round-arch tripartite window do not read as the photographed gabled front, round-arch entries
    are distorted slashes, and roofs are flat hip slabs.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.0
footprint_problem: merged main/wing/entry footprint; tower simplified
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.138412475
  lat: 44.80854301875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000668e9bd0da4852c03ed1d09a7a674640f05d3931da4852c06dab59677c67464078dfe7aedb4852c00de59f747d674640a87d29f2da4852c024d97e8d7f674640b4cc2214db4852c0008dd2a57f6746406601c92adb4852c00cc5c2b57f674640848da152db4852c0d03648d27f6746406041f56adb4852c0712e0fe37f674640544e2091db4852c0a1e0bdfe7f6746409021b6aadb4852c06b573211806746405aaf33cfdb4852c0718a332b80674640bf0177eadb4852c0d0c07e3e80674640d1f69e80dc4852c03b8bdea98067464005042967de4852c050c6f8307b674640d6b3d606dd4852c0e54350357a674640e8386d7cdc4852c0f67af7c77b674640668e9bd0da4852c03ed1d09a7a674640
  bbox:
  - -73.1385744
  - 44.808417
  - -73.1383174
  - 44.808614
publishable: false
---

# 96000257 — St. Albans Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1898 Richardsonian Romanesque town hall/school, two-story c.30x40ft brick, rock-faced ashlar limestone foundation (Section 7).
- Three-by-six-bay main block intersected by two-by-one-bay hip wing; engaged tower with gable roof and tall round-arch tripartite window.
- Slate hip roofs, exposed rafters, round-arch entries, paired sash, corbelled chimneys; photos confirm brick hall/tower.

## Match decision

confident: footprint 3.1m, L plan main + wing. Chosen a6d01b8c-0b90-49af-bebd-6b396905f85f score 36.9, dist 3.1m,
area 222.4m2, Overture height 7.2, name None,
evidence ['dist 3.1m']. Anchor = footprint ring vertex-mean
(-73.138412475, 44.80854301875), never the NRHP point [-73.13855291199997, 44.808407671000055].
Footprint problem: merged main/wing/entry footprint; tower simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.6m; Overture height 7.2m eave scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.5 (massing/roof 3.0,
openings/bays 2.5, features 2.0, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
L-plan main block + hip wing and chimneys read, but engaged tower/tall round-arch tripartite window and round-arch entries do not read, windows generic arched slashes, walls tan vs brick with limestone foundation. Identity: confident: footprint 3.1m, L plan main + wing. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Engaged tower enlarged and brought forward with gable roof, round-arch entry and the tall round-arch tripartite window (arched centre, narrow flanks) reading on its front; round-arch wing entry added; front/rear fenestration is paired sash in regular bays; ashlar limestone foundation band, exposed-rafter brackets under the eaves and corbelled brick chimneys; walls render brick with dark glazing.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
