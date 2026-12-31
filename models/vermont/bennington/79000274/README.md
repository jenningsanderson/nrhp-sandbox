---
nrhp_ref: '79000274'
name: Mathews, David, House
state: vermont
county: Bennington
city: Bennington
address: VT 67
gers_id: 81c842c3-8d3e-468a-b0bb-cbd1b9165cbc
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; West-end interior
  chimney pair, fanlights/sidelights on both entries, splayed-arch lintels, triglyph frieze, Flemish-bond
  header patterning and exposed-basement band fix the stage-3 chimney/detail discrepancy with the 5-bay
  Federal massing retained; still held because identity remains the assumptive named match, chimneys read
  oversize at the ridge, Flemish patterning/frieze are sparse applied blocks, and side elevations remain
  largely blank with plain sash.
lon: -73.27443654999999
lat: 42.940666475
eave_height_m: 8.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000274
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; West-end interior
    chimney pair, fanlights/sidelights on both entries, splayed-arch lintels, triglyph frieze, Flemish-bond
    header patterning and exposed-basement band fix the stage-3 chimney/detail discrepancy with the 5-bay
    Federal massing retained; still held because identity remains the assumptive named match, chimneys
    read oversize at the ridge, Flemish patterning/frieze are sparse applied blocks, and side elevations
    remain largely blank with plain sash.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: none; west modern addition not in footprint
sculpt: sculpt.py
anchor:
  lon: -73.27443654999999
  lat: 42.940666475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000622937f6915152c0e80a009f69784540c14879f7915152c09c65bbe7657845407b606cc68e5152c073e60de6657845401c412ac58e5152c029cc7b9c69784540622937f6915152c0e80a009f69784540
  bbox:
  - -73.2745341
  - 42.9406097
  - -73.274339
  - 42.9407233
publishable: false
---

# 79000274 — Mathews, David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 5d44fffb186a7e81439117b80af4c8cd), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- Federal brick 'State Line House', VT/NY border through building; north principal facade 5 bays, central entries both floors with semicircular fanlights, sidelights, splayed brick arches (Sec.7).
- South side three stories on sloping site with exposed brick basement; patterned Flemish-bond brickwork, full Doric frieze/cornice circling roof, gable roof with two interior end chimneys west.

## Match decision

assumptive named match: 'David Mathews House' 26.3m, score 30.8; nearer unnamed candidate rejected. Footprint problem: none; west modern addition not in footprint.
Anchor = footprint ring vertex-mean (-73.27443654999999, 42.940666475), never the NRHP point.
Eave 8.4m, total 11.4m; Overture height None.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.10/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 3.5). Largest discrepancy: Both chimneys sit at/near plan centre instead of the documented pair of interior end chimneys at the west end; only one fanlight arch, no sidelights, splayed arches, Flemish-bond patterning or Doric frieze beyond plain bands; identity is an assumptive named match.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Both chimneys moved from plan centre to the documented interior pair at the west end (taller, through the ridge ends), semicircular fanlights added over both central entries on both floors/faces with sidelights, splayed-arch lintels over the front windows, Doric triglyph frieze blocks under the cornice front and rear, Flemish-bond header patterning on the front, and an exposed-basement band for the sloping south side. Identity remains the flagged assumptive named match.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 5d44fffb186a7e81439117b80af4c8cd). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
