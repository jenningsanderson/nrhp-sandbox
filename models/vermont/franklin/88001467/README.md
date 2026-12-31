---
nrhp_ref: '88001467'
name: St. Bartholomew's Episcopal Church
state: vermont
county: Franklin
city: Montgomery
address: VT 118
gers_id: e2d14596-80b7-4bc3-9ac8-3ddf9ed3f2cd
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Crenelated clock
  tower with clock face, louvered stage and white walls now read, fixing the stage-3 outline-only tower;
  still held because footprint fit remains 1.5 (footprint far larger than the documented 22x36ft church),
  nave roof is a flat grey slab, and tall lancet windows are sparse X-slashes with chancel simplified.
lon: -72.640471925
lat: 44.9017230375
eave_height_m: 5.2
total_height_m: 13.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001467
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Crenelated clock
    tower with clock face, louvered stage and white walls now read, fixing the stage-3 outline-only tower;
    still held because footprint fit remains 1.5 (footprint far larger than the documented 22x36ft church),
    nave roof is a flat grey slab, and tall lancet windows are sparse X-slashes with chancel simplified.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 1.5
footprint_problem: point error; footprint merges church + chancel, tower at front edge
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.640471925
  lat: 44.9017230375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b320393eff2852c0a91cee7e70734640cab8f30e012952c0f7ab00df6d734640a2009bbdfd2852c08978904369734640a8644a35fd2852c02956b2086a7346402b5d0bc4fc2852c0dca4fd6a69734640975bb5c6fb2852c0edad92d96a7346401463f437fc2852c0a59f70766b7346408b68e0ecfb2852c03ae97de36b734640b320393eff2852c0a91cee7e70734640
  bbox:
  - -72.6406896
  - 44.9016499
  - -72.6403672
  - 44.9018706
publishable: false
---

# 88001467 — St. Bartholomew's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1832-35 Gothic Revival former church, 1-story wood-frame clapboard rectangle, fieldstone foundation, slate gable roof (Section 7).
- Three-bay gable front 22ft, eaves sides 36ft, tall lancet windows, box cornice/Doric frieze.
- Central three-stage bell tower with crenelated parapet/clock, rear chancel wing/vestry sheds; photos confirm tower/chancel.

## Match decision

reassigned-confident by exact name Saint Bartholomews Episcopal Church; NRHP point c.203m away is erroneous. Chosen e2d14596-80b7-4bc3-9ac8-3ddf9ed3f2cd score 23.5, dist 202.8m,
area 299.4m2, Overture height 5.177121162414551, name 'Saint Bartholomews Episcopal Church',
evidence ["name-sim 0.94 'Saint Bartholomews Episcopal Church'"]. Anchor = footprint ring vertex-mean
(-72.640471925, 44.9017230375), never the NRHP point [-72.63799179499995, 44.90240651000005].
Footprint problem: point error; footprint merges church + chancel, tower at front edge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.2m/ridge 8.8m/tower 14.8m; Overture height 5.2m eave scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.1 (massing/roof 2.5,
openings/bays 2.0, features 2.5, materials/color
2.0, footprint fit 1.5). Largest discrepancy:
Crenelated clock tower reads in outline but clock/louvered stages and tall lancet windows absent; nave/chancel foreshorten into a steep hip-like mass, walls tan vs white clapboard, footprint far larger than documented 22x36ft church. Identity: reassigned-confident by exact name Saint Bartholomews Episcopal Church; NRHP point c.203m away is erroneous. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Nave rebuilt at the documented 22x36 ft (stage 3 modelled it roughly twice as long inside an oversize merged footprint, hence footprint fit 1.5; the model is now rooted at the tower/front edge at documented size and the excess footprint is recorded as the footprint problem). Three-stage tower reads with louvered stage, clock faces on three sides and a full crenelated parapet; tall lancet windows in three bays each side and on the three-bay gable front; box cornice with bracketed Doric frieze; chancel and vestry shed as separate volumes; walls render white clapboard.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
