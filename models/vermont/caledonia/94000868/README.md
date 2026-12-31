---
nrhp_ref: '94000868'
name: Marshall, Caleb H., House
state: vermont
county: Caledonia
city: St. Johnsbury
address: 53 Summer St.
gers_id: 5c151b00-2da5-48e3-9e4f-bb723c9878e3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Wraparound hip porch
  with colonnettes/aprons, polygonal bay, north cross gable with round-headed windows and rear double-decker
  porch fix the stage-3 thin-slab porch discrepancy; still held because cross gable/bay remain weak, the
  merged garage/rear-wing zones are huge largely blank masses, and porch projections extend beyond the
  footprint outline.
lon: -72.02115193888889
lat: 44.421536172222226
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000868
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Wraparound hip
    porch with colonnettes/aprons, polygonal bay, north cross gable with round-headed windows and rear
    double-decker porch fix the stage-3 thin-slab porch discrepancy; still held because cross gable/bay
    remain weak, the merged garage/rear-wing zones are huge largely blank masses, and porch projections
    extend beyond the footprint outline.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: complex merged footprint; garage zone modelled as north mass, junctions simplified
sculpt: sculpt.py
anchor:
  lon: -72.02115193888889
  lat: 44.421536172222226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000c740e8ea580152c08d77ec0cf83546404ff344c6590152c099391389f8354640c68267e7590152c00af5f411f8354640effbdc755b0152c0da84c5f2f8354640ef0f4a4e5c0152c0d68b46e3f5354640f9dfa52f5f0152c09ffc8282f73546400a1ae9fb5f0152c06bad799ff435464083e629615c0152c0f5b06197f2354640f51439445c0152c036fc1301f335464055ca2198590152c0c6bc337ff13546407f1bbd75590152c0fbfd07fdf1354640f67f69ac580152c07ef6c88bf1354640fd112b48580152c03c0103f7f235464085ad7e11590152c0b9084268f33546409dc13ae9580152c04e8061f9f335464020ce6850590152c06b234333f435464097bc4bf3580152c08e3ba583f5354640b4d25a87590152c01d52b1d6f5354640c740e8ea580152c08d77ec0cf8354640
  bbox:
  - -72.0214834
  - 44.4214324
  - -72.0210133
  - 44.4216598
publishable: false
---

# 94000868 — Marshall, Caleb H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Large 2.5-story gable-front Italianate house c.1858, brackets and bay windows, Colonial Revival porch, long 2-story rear wing with matching double-decker porch (Section 7).
- Brick foundation, asbestos siding, asphalt roof, cross gable north side, paired eave brackets, round-headed gable windows; sidehall entrance left bay of 2-bay front, polygonal bay right bay.
- Wraparound 1-story hip-roof porch Tuscan colonnettes/shingled apron. Footprint merges house + rear wing + garage zone (509m2).

## Match decision

confident (point-in-footprint, score 90). Chosen 5c151b00-2da5-48e3-9e4f-bb723c9878e3 score 90.0, dist 0.0m,
area 508.6m2, Overture height 8.8, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.02115193888889, 44.421536172222226), never the NRHP point [-72.02117824299995, 44.421483256000045].
Footprint problem: complex merged footprint; garage zone modelled as north mass, junctions simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/ridge 11.0m; Overture height 8.8m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.0 (massing/roof 3.0,
openings/bays 3.0, features 3.0, materials/color
3.0, footprint fit 3.0). Largest discrepancy:
Porches read as thin slabs on posts; wraparound hip porch, polygonal bay, cross gable and round-headed gable windows weak, garage zone modelled as extra north mass in merged footprint. Identity: confident (point-in-footprint, score 90). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Wraparound hip porch built across front and side return (decks, hip roofs, shingled aprons, entablatures, Tuscan colonnettes); bay rebuilt polygonal with canted-face windows and faceted hip; north cross gable with round-headed window and paired round-head gable window added; paired eave brackets, rear-wing double-decker porch decks/rails, garage-zone door and brick foundation added; asbestos siding lightened.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
