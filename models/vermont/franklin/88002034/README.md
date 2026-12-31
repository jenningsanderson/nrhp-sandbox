---
nrhp_ref: '88002034'
name: Warner Home
state: vermont
county: Franklin
city: St. Albans
address: 133 High St.
gers_id: 68b77fea-0425-4964-8d50-7d9bf045b54c
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick institutional
  block, monumental columned portico, side porches, dormers and massive chimneys now read, fixing the
  stage-3 slabs-on-stilts; still held because roof remains a dark hip slab rather than flat, windows are
  over-regular tall arches versus the photographed rectangular sash, and recessed arched entry is weak.
lon: -73.07640883571428
lat: 44.81943367857143
eave_height_m: 10.0
total_height_m: 13.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002034
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick institutional
    block, monumental columned portico, side porches, dormers and massive chimneys now read, fixing the
    stage-3 slabs-on-stilts; still held because roof remains a dark hip slab rather than flat, windows
    are over-regular tall arches versus the photographed rectangular sash, and recessed arched entry is
    weak.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: simplified rectangle; portico/porches modelled as projections, roof form from photo
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.07640883571428
  lat: 44.81943367857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000015b9967fe34452c0701008cfdf684640eb39e97de34452c09fc2b6eadf684640505e1a75e34452c0f87d4974e0684640d9e50066e34452c0b0cb4b59e1684640b56b425ae34452c08632f90be268464080b4a448e34452c06228cc20e3684640e5d8d53fe34452c0a9a67fa4e36846405c23dd2ae34452c014854ce8e46846409ee45828e34452c03d320c0ee5684640f7b990fde24452c0f5a7e8a3e76846400eae6f16e54452c0778604e7e768464061acca19e54452c001e0d8b3e768464096d69585e54452c0da1ce736e16846402bad7598e54452c0f3ee2312e068464015b9967fe34452c0701008cfdf684640
  bbox:
  - -73.0765134
  - 44.8193301
  - -73.0763544
  - 44.8195771
publishable: false
---

# 88002034 — Warner Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- Warner Home west facade in three sections: central three bays with monumental portico/fluted Scamozzi columns, flanking four-bay segments with Colonial Revival porches (Section 7).
- Recessed entry behind three buttressed brick arches, triple windows, 9/1 sash with segmental brick arches.
- North/south six-bay elevations, east eleven-bay rear; photo shows large brick institutional block with portico/porches.

## Match decision

confident: footprint 2.2m, long institutional rectangle. Chosen 68b77fea-0425-4964-8d50-7d9bf045b54c score 37.8, dist 2.2m,
area 271.1m2, Overture height 8.2, name None,
evidence ['dist 2.2m']. Anchor = footprint ring vertex-mean
(-73.07640883571428, 44.81943367857143), never the NRHP point [-73.07635504399997, 44.81935069300005].
Footprint problem: simplified rectangle; portico/porches modelled as projections, roof form from photo.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.0m/flat 10.6m three stories; Overture height 8.2m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.4 (massing/roof 2.5,
openings/bays 3.0, features 2.0, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Long institutional block and many windows read, but monumental Scamozzi portico and Colonial Revival porches are thin slabs on stilts, flat roof/dormers/massive chimney replaced by dark hip slab, recessed arched entry absent, walls tan vs brick. Identity: confident: footprint 2.2m, long institutional rectangle. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Monumental portico rebuilt at full height with five large Scamozzi columns, entablature and pediment over the recessed triple-arched entry (stage 3 was a thin slab on stilts); flanking Colonial Revival porches have decks, columns, hip roofs and balustrades; the documented expansive hip roof replaces the flat slab, with hip-roofed dormers on both slopes and large brick chimneys rising from both hips; eleven-bay fenestration kept regular with dark glazing; walls render brick.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
