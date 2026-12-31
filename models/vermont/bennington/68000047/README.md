---
nrhp_ref: '68000047'
name: Frost, Robert, Farm
state: vermont
county: Bennington
city: South Shaftsbury
address: 0.25 mi. W of U.S. 7 on Buck Hill Rd.
gers_id: b0cfc4ac-5321-42be-b0cd-227631a9a689
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Nomination not
  digitized, substitute sources and assumptive house identity: dormers, entry surround and foundation/eaves
  bands were added, but no readable central chimney appears in any azimuth, the roof remains oversize
  for a 1.5-story Cape, front 5-bay fenestration does not read (irregular triangular/hourglass windows),
  and barn/studios remain excluded; identity and footprint remain flagged.'
lon: -73.19699835
lat: 42.94216995
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000047
  substitute: NPS NHL page + Wikipedia (nomination Text/Photos not digitized)
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Nomination not
    digitized, substitute sources and assumptive house identity: dormers, entry surround and foundation/eaves
    bands were added, but no readable central chimney appears in any azimuth, the roof remains oversize
    for a 1.5-story Cape, front 5-bay fenestration does not read (irregular triangular/hourglass windows),
    and barn/studios remain excluded; identity and footprint remain flagged.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 2.5
footprint_problem: top candidate is the barn complex (575m2), explicitly rejected; house footprint reassigned
  within NRHP polygon; Overture height 9.9m disagrees with 1.5-story Cape form
sculpt: sculpt.py
anchor:
  lon: -73.19699835
  lat: 42.94216995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005e7e4c109a4c52c0248914b9967845405e7e4c109a4c52c063dcc3149b784540577325a79b4c52c063dcc3149b784540577325a79b4c52c06acd45329a78454027d5e3639c4c52c06acd45329a78454027d5e3639c4c52c08229b9799978454027d5e3639c4c52c0248914b99678454080d82d5d9c4c52c0248914b9967845405e7e4c109a4c52c0248914b996784540
  bbox:
  - -73.1970453
  - 42.9420997
  - -73.1969033
  - 42.9422327
publishable: false
---

# 68000047 — Frost, Robert, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 4099a8bc88d1b1bf4c246a5bf62dc1bb), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 'The Gully' main house: 1.5-story frame/clapboard Cape Cod cottage built c.1790, altered by Frost after 1929 and by later owners (substitute: NPS NHL page/Wikipedia; nomination Text/Photos not digitized).
- Farm complex with barn and two small frame studio structures; NHL designation withdrawn 1986 after extensive alterations, NR listing remains.

## Match decision

reassigned by programme within polygon (house east of barn); identity assumptive, flagged. Footprint problem: top candidate is the barn complex (575m2), explicitly rejected; house footprint reassigned within NRHP polygon; Overture height 9.9m disagrees with 1.5-story Cape form.
Anchor = footprint ring vertex-mean (-73.19699835, 42.94216995), never the NRHP point.
Eave 4.4m, total 7.6m; Overture height 9.9.

Materials gap/substitute: NPS NHL page + Wikipedia (nomination Text/Photos not digitized)

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 2.5). Largest discrepancy: Nomination not digitized, substitute sources and assumptive house identity: 1.5-story Cape renders with an oversize hip/gable roof, tiny dormers, sparse irregular windows, no readable central chimney or farm-complex context (barn/studios excluded), and a slab/ramp porch; identity and footprint remain flagged.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Cape identity strengthened without enlarging the (flagged, assumptive) footprint: readable central chimney, larger dormers on both slopes, regular 5-bay front fenestration with a pilastered entry surround and entablature instead of the slab/ramp porch, regular side/rear windows, gable attic windows, foundation and eaves-cornice bands. Barn/studios remain excluded; identity and footprint remain flagged as in the judge note.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 4099a8bc88d1b1bf4c246a5bf62dc1bb). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
